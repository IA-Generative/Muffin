import asyncio
import hashlib
import json
import uuid
from collections import defaultdict
from collections.abc import Mapping, Sequence

from loguru import logger
from openai import AsyncOpenAI
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import LlmSettings, SearchSettings
from app.connectors import async_redis
from app.models.chunk import Chunk
from app.models.document import Document
from app.models.qa import QaPair
from app.repositories.chunk_repository import ChunkRepository
from app.repositories.collection_hierarchy_repository import CollectionHierarchyRepository
from app.repositories.collection_repository import CollectionRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.qa_pair_repository import QaPairRepository
from app.schemas.collection import CollectionPathItem
from app.services import reranker, vector_store
from app.services.embedding_model_lookup import default_embedding_model

# Module attribute (not closed over), same reasoning as app/routers/internal_llm.py: tests
# swap this out with monkeypatch.setattr without a live LLM hub.
_llm_settings = LlmSettings()
_search_settings = SearchSettings()
_openai_client = (
    AsyncOpenAI(api_key=_llm_settings.OPENAI_API_KEY, base_url=_llm_settings.OPENAI_API_BASE_URL)
    if _llm_settings.is_configured
    else None
)


class SearchService:
    """Hybrid (BM25 + vector) search across the selected collections (§14 of the
    research-agent brief) - Qdrant holds the vectors (the embedding and the sparse BM25 one), the
    score a search returns being the cosine of the embedding with the query's. Postgres remains the
    source of truth for the text. A collection's chunks were embedded with
    that collection's own embedding_model (worker/document_process, at chunk creation time), so
    the query is embedded once per distinct model among the selected collections, not once
    overall."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.chunks = ChunkRepository(db)
        self.collections = CollectionRepository(db)
        self.hierarchy = CollectionHierarchyRepository(db)
        self.qa_pairs = QaPairRepository(db)
        self.documents = DocumentRepository(db)
        # The rating the reranking service gave each passage of the last `search`, by chunk id: empty when it did not
        # rerank. Beside the results rather than in them, which are read as (chunk, document, collection, cosine).
        self.rerank_scores: dict[uuid.UUID, float] = {}

    async def resolve_scope(self, collection_ids: list[uuid.UUID], include_descendants: bool) -> list[uuid.UUID]:
        """The collections a search actually queries (#217). Opt-in, never implied: each
        collection has its own index, so a subtree costs one index query per descendant - the
        research agent decides how deep to go (#219) rather than every search widening itself.

        No access check here, on purpose: callers only ever pass collections the user can read,
        and read access is inherited down the tree (#216), so the whole subtree is readable too."""
        if not include_descendants:
            return collection_ids
        return await self.hierarchy.subtree_ids(collection_ids)

    async def collection_paths(
        self, result_collection_ids: set[uuid.UUID], requested_ids: list[uuid.UUID]
    ) -> dict[uuid.UUID, list[CollectionPathItem]]:
        """For each collection a result came from, its path from the highest requested
        collection above it (or itself) down to itself, inclusive - e.g. ["Policies", "HR",
        "Leave"] for a result in Leave when Policies was searched with its descendants.

        Never above the requested collections: this route has no user to check the rest of the
        tree against, and an ancestor of a collection shared on its own isn't readable (#216)."""
        requested = set(requested_ids)
        own = await self.hierarchy.names(list(result_collection_ids))
        chains = await self.hierarchy.ancestor_chains(list(result_collection_ids))
        paths = {}
        for collection_id, node in own.items():
            chain = [node, *chains.get(collection_id, [])]
            top = max((index for index, item in enumerate(chain) if item.id in requested), default=0)
            paths[collection_id] = [
                CollectionPathItem(id=item.id, name=item.name) for item in reversed(chain[: top + 1])
            ]
        return paths

    async def search(
        self, collection_ids: list[uuid.UUID], query: str, limit: int
    ) -> Sequence[tuple[Chunk, str, uuid.UUID, float]]:
        self.rerank_scores = {}
        if _openai_client is None:
            return []

        # Reranking (#511) reads more passages than are kept, when a collection of the search asks for it.
        rerank = reranker.is_enabled() and bool(await self.collections.rerank_enabled_ids(collection_ids))
        fetch = max(limit, reranker.candidates()) if rerank else limit

        models_by_collection = await self.collections.get_embedding_models(collection_ids)
        collections_by_model: dict[str, list[uuid.UUID]] = defaultdict(list)
        for collection_id, model in models_by_collection.items():
            collections_by_model[model].append(collection_id)
        # The collections copied from Open WebUI (#453) are read in its Qdrant, as it writes it.
        copied = await self.collections.get_external_ids(list(models_by_collection))

        scored_ids: dict[uuid.UUID, float] = {}
        for model, collections_for_model in collections_by_model.items():
            try:
                query_embedding = await self._embed(model, query)
            except Exception:
                # A misconfigured/unavailable embedding model for this one group of collections
                # must not fail collections using a different, working model (§29: one bad
                # branch doesn't take the whole search down) - they just contribute no results.
                logger.exception(f"Failed to embed the search query with model '{model}'")
                continue
            for collection_id in collections_for_model:
                if collection_id in copied:
                    name = vector_store.external_collection_name(copied[collection_id][1])
                    hits = vector_store.search_external(name, query_embedding, fetch)
                else:
                    hits = vector_store.search(collection_id, query, query_embedding, fetch)
                for chunk_id, score in hits:
                    scored_ids[chunk_id] = max(score, scored_ids.get(chunk_id, float("-inf")))

        top_ids = sorted(scored_ids, key=lambda chunk_id: scored_ids[chunk_id], reverse=True)[:fetch]
        rows = await self.chunks.get_by_ids(top_ids)
        # `IN (...)` doesn't preserve order - re-sort by score since that's the ranking callers
        # (the research agent's search_knowledge_base) actually rely on.
        ranked = sorted(
            (
                (chunk, document_name, collection_id, scored_ids[chunk.id])
                for chunk, document_name, collection_id in rows
            ),
            key=lambda row: row[3],
            reverse=True,
        )
        if rerank:
            ranked = await self._reranked(query, ranked)
        return ranked[:limit]

    async def _reranked(
        self, query: str, ranked: list[tuple[Chunk, str, uuid.UUID, float]]
    ) -> list[tuple[Chunk, str, uuid.UUID, float]]:
        """The candidates in the order of the reranking service's ratings (#511), their score still the cosine. They
        stay as they were when the service cannot be used."""
        ratings = await reranker.rerank(query, [row[0].text for row in ranked])
        if ratings is None:
            return ranked
        self.rerank_scores = {row[0].id: rating for row, rating in zip(ranked, ratings, strict=True)}
        return sorted(ranked, key=lambda row: self.rerank_scores[row[0].id], reverse=True)

    async def search_qa(
        self, collection_ids: list[uuid.UUID], query: str, limit: int
    ) -> Sequence[tuple[QaPair, uuid.UUID, float]]:
        """QA-first retrieval tier (§ research agent): a previously answered question, matched by
        embedding its *question* text the same way a chunk's body text is - same vector space,
        same collection, just filtered to QA-kind points (see vector_store.search_qa).

        A collection copied from Open WebUI (#453) has no QA points - and no summaries - in an index of
        Muffin's, so this tier and the next find nothing there and the chunks answer."""
        if _openai_client is None:
            return []

        models_by_collection = await self.collections.get_embedding_models(collection_ids)
        collections_by_model: dict[str, list[uuid.UUID]] = defaultdict(list)
        for collection_id, model in models_by_collection.items():
            collections_by_model[model].append(collection_id)

        scored_by_id: dict[uuid.UUID, tuple[uuid.UUID, float]] = {}
        for model, collections_for_model in collections_by_model.items():
            try:
                query_embedding = await self._embed(model, query)
            except Exception:
                logger.exception(f"Failed to embed the QA search query with model '{model}'")
                continue
            for collection_id in collections_for_model:
                for qa_pair_id, score in vector_store.search_qa(collection_id, query, query_embedding, limit):
                    if qa_pair_id not in scored_by_id or score > scored_by_id[qa_pair_id][1]:
                        scored_by_id[qa_pair_id] = (collection_id, score)

        top_ids = sorted(scored_by_id, key=lambda qa_pair_id: scored_by_id[qa_pair_id][1], reverse=True)[:limit]
        rows = await self.qa_pairs.get_by_ids(top_ids)
        return sorted(
            ((qa_pair, scored_by_id[qa_pair.id][0], scored_by_id[qa_pair.id][1]) for qa_pair in rows),
            key=lambda row: row[2],
            reverse=True,
        )

    async def search_summaries(
        self, collection_ids: list[uuid.UUID], query: str, limit: int
    ) -> Sequence[tuple[Document, float]]:
        """Tier 2 of the research agent's retrieval cascade (§ QA -> summaries -> chunks): the
        top-K documents whose *summary* embedding is closest to the query - never every summary
        in the collection, which wouldn't scale to a collection with hundreds of documents."""
        if _openai_client is None:
            return []

        models_by_collection = await self.collections.get_embedding_models(collection_ids)
        collections_by_model: dict[str, list[uuid.UUID]] = defaultdict(list)
        for collection_id, model in models_by_collection.items():
            collections_by_model[model].append(collection_id)

        scored_ids: dict[uuid.UUID, float] = {}
        for model, collections_for_model in collections_by_model.items():
            try:
                query_embedding = await self._embed(model, query)
            except Exception:
                logger.exception(f"Failed to embed the summary search query with model '{model}'")
                continue
            for collection_id in collections_for_model:
                for document_id, score in vector_store.search_summaries(collection_id, query, query_embedding, limit):
                    scored_ids[document_id] = max(score, scored_ids.get(document_id, float("-inf")))

        top_ids = sorted(scored_ids, key=lambda document_id: scored_ids[document_id], reverse=True)[:limit]
        rows = await self.documents.get_by_ids(top_ids)
        return sorted(((document, scored_ids[document.id]) for document in rows), key=lambda row: row[1], reverse=True)

    async def search_points(
        self,
        collection_ids: list[uuid.UUID],
        query: str,
        limit: int,
        documents: Mapping[uuid.UUID, Sequence[tuple[uuid.UUID, str | None]]] | None = None,
    ) -> list[tuple[uuid.UUID, uuid.UUID, float]]:
        """The best points of these collections for a question, of every kind and with no cascade (#467):
        (point id, collection id, score), best first. A collection copied from Open WebUI is read in its own Qdrant,
        where there are only chunks (#453). One that cannot be searched - a model that fails to embed the query - gives
        nothing, and the others answer.

        `documents` restricts the search to files (#602): collection id -> (document id, id in the other system) of
        the files to search in it. A collection with none of them is not searched."""
        if _openai_client is None or not collection_ids:
            return []
        models_by_collection = await self.collections.get_embedding_models(collection_ids)
        copied = await self.collections.get_external_ids(list(models_by_collection))
        embeddings: dict[str, list[float] | None] = {}
        hits: list[tuple[uuid.UUID, uuid.UUID, float]] = []
        for collection_id, model in models_by_collection.items():
            if model not in embeddings:
                try:
                    embeddings[model] = await self._embed(model, query)
                except Exception:
                    logger.exception(f"Failed to embed the search query with model '{model}'")
                    embeddings[model] = None
            embedding = embeddings[model]
            if embedding is None:
                continue
            files = None if documents is None else documents.get(collection_id, ())
            if files is not None and not files:
                continue
            if collection_id in copied:
                # Open WebUI's id of a file is what follows the knowledge base's in the id Muffin copied it under.
                only = {} if files is None else {"file_ids": [ext.partition("/")[2] for _, ext in files if ext]}
                found = vector_store.search_external(
                    vector_store.external_collection_name(copied[collection_id][1]), embedding, limit, **only
                )
            else:
                only = {} if files is None else {"document_ids": [document_id for document_id, _ in files]}
                found = vector_store.search_any(collection_id, query, embedding, limit, **only)
            hits.extend((point_id, collection_id, score) for point_id, score in found)
        return sorted(hits, key=lambda hit: hit[2], reverse=True)[:limit]

    async def search_collections(
        self, collection_ids: list[uuid.UUID], query: str, limit: int
    ) -> Sequence[tuple[uuid.UUID, float]]:
        """Vector search over collection *descriptions*, not their content (§ VDB routing
        pre-filter, §122 file-filing suggestion). Unlike search/search_qa/search_summaries
        above, every collection's description shares one embedding space (the admin-configured
        default_embedding_model - see app/services/embedding_model_lookup.py and
        worker/document_process's update_collection_description), so the query is only ever
        embedded once here, never once per collection's own chunk embedding_model."""
        if _openai_client is None or not collection_ids:
            return []
        model = await default_embedding_model(self.db)
        if model is None:
            return []
        try:
            query_embedding = await self._embed(model, query)
        except Exception:
            logger.exception("Failed to embed the collection-search query")
            return []
        return vector_store.search_collections(query, query_embedding, collection_ids, limit)

    async def _embed(self, model: str, text: str) -> list[float]:
        return await embed_query(model, text)


async def embed_texts(model: str, texts: list[str], batch: int = 64) -> list[list[float]]:
    """Several texts embedded together: one call for `batch` of them instead of one each."""
    embeddings: list[list[float]] = []
    for start in range(0, len(texts), batch):
        result = await _openai_client.embeddings.create(model=model, input=texts[start : start + batch])
        embeddings.extend(item.embedding for item in sorted(result.data, key=lambda item: item.index))
    return embeddings


async def embed_text(model: str, text: str) -> list[float]:
    """Shared by every embedding call site that isn't a chunk (whose embedding is always computed
    worker-side and sent along, see ChunkCreate.embedding): query embeddings for chunk/QA/summary
    search all go through this exact same client/call."""
    result = await _openai_client.embeddings.create(model=model, input=text)
    return result.data[0].embedding


# Questions being embedded right now, by (model, text): a second search for the same question, started while the first
# one waits for the model, waits for that answer instead of asking again.
_in_flight: dict[tuple[str, str], asyncio.Future[list[float]]] = {}
# A question longer than this is not kept: it is not one a person retypes.
_CACHEABLE_CHARS = 2000


def _cache_key(model: str, text: str) -> str:
    return "embedding:q:" + hashlib.sha256(f"{model}\0{text}".encode()).hexdigest()


async def embed_query(model: str, text: str) -> list[float]:
    """The embedding of a question - the same call as embed_text, made once for every search of the same question.

    One question is searched in the chunks, the answered questions, the summaries, the descriptions of the collections
    and the assistants, often at the same time and with the same model: they share one call, and the next search of it
    (the user retypes, the agent asks again) finds it kept for a few minutes. Only what is a question is kept - a
    document's text goes through embed_text. Redis being down only costs the saving, never the search."""
    ttl = _search_settings.SEARCH_EMBEDDING_CACHE_SECONDS
    if ttl <= 0 or len(text) > _CACHEABLE_CHARS:
        return await embed_text(model, text)
    key = (model, text)
    pending = _in_flight.get(key)
    if pending is not None:
        return await asyncio.shield(pending)
    pending = asyncio.get_running_loop().create_future()
    _in_flight[key] = pending
    try:
        embedding = await _cached_embedding(model, text, ttl)
        pending.set_result(embedding)
        return embedding
    except BaseException as error:
        pending.set_exception(error)
        pending.exception()  # read here: nobody else may be waiting, and an unread one is logged as a mistake
        raise
    finally:
        _in_flight.pop(key, None)


async def _cached_embedding(model: str, text: str, ttl: int) -> list[float]:
    redis_key = _cache_key(model, text)
    try:
        cached = await async_redis().get(redis_key)
        if cached is not None:
            return json.loads(cached)
    except Exception:
        logger.warning("The embedding cache could not be read", exc_info=True)
    embedding = await embed_text(model, text)
    try:
        await async_redis().set(redis_key, json.dumps(embedding), ex=ttl)
    except Exception:
        logger.warning("The embedding cache could not be written", exc_info=True)
    return embedding
