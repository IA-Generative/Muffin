import uuid
from collections.abc import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.config import McpSettings
from app.core.security.factory import RequestContext
from app.repositories.collection_hierarchy_repository import CollectionHierarchyRepository
from app.repositories.collection_repository import CollectionRepository
from app.repositories.document_repository import DocumentRepository
from app.schemas.mcp import (
    CollectionInfo,
    CollectionList,
    DocumentInfo,
    DocumentList,
    DocumentPageText,
    DocumentText,
)
from app.services.mcp_search_service import NoAccessibleCollectionError, collection_url, document_url

_mcp_settings = McpSettings()
_PAGES_PER_READ = 20


def _bounded(value: int | None, default: int, ceiling: int) -> int:
    return max(1, min(value if value is not None else default, ceiling))


def _preview(text: str | None) -> str | None:
    if not text:
        return None
    limit = _mcp_settings.MCP_SUMMARY_PREVIEW_CHARS
    return text if len(text) <= limit else text[:limit].rstrip() + "…"


class McpBrowseService:
    """What the MCP tools that browse do (#602): list the collections, list the documents of one, read a document.
    Only what the caller can read - the same barrier as the search - and nothing written."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.collections = CollectionRepository(db)
        self.documents = DocumentRepository(db)
        self.hierarchy = CollectionHierarchyRepository(db)

    async def list_collections(
        self, user: RequestContext, parent_id: uuid.UUID | None, limit: int | None, offset: int | None
    ) -> CollectionList:
        """The collections the caller can read by name, or, with `parent_id`, those directly in that one."""
        accessible = await self.collections.accessible_ids(user.user_id, user.groups)
        if parent_id is not None and parent_id not in accessible:
            raise NoAccessibleCollectionError("The collection asked for does not exist or cannot be read")
        rows = [
            collection
            for collection in await self.collections.get_by_ids(list(accessible))
            if parent_id is None or collection.parent_id == parent_id
        ]
        rows.sort(key=lambda collection: (collection.name.casefold(), str(collection.id)))
        limit = _bounded(limit, _mcp_settings.MCP_LIST_LIMIT, _mcp_settings.MCP_LIST_LIMIT_CEILING)
        shown = rows[max(offset or 0, 0) : max(offset or 0, 0) + limit]
        ids = [collection.id for collection in shown]
        chains = await self.hierarchy.ancestor_chains(ids)
        counts = await self.documents.counts_by_collection(ids)
        return CollectionList(
            total=len(rows),
            collections=[
                CollectionInfo(
                    id=collection.id,
                    name=collection.name,
                    # Only the ancestors the caller may read: the name of one they may not is not theirs to know (#216).
                    path=[
                        *(a.name for a in reversed(chains.get(collection.id, [])) if a.id in accessible),
                        collection.name,
                    ],
                    description=collection.description or "",
                    parent_id=collection.parent_id if collection.parent_id in accessible else None,
                    source=collection.source,
                    external_id=collection.external_id,
                    document_count=counts.get(collection.id, 0),
                    url=collection_url(collection.id),
                )
                for collection in shown
            ],
        )

    async def list_documents(
        self,
        user: RequestContext,
        collection_id: uuid.UUID | None,
        external_collection_id: str | None,
        source: str,
        limit: int | None,
        offset: int | None,
    ) -> DocumentList:
        accessible = await self.collections.accessible_ids(user.user_id, user.groups)
        if collection_id is None and external_collection_id is not None:
            collection_id = (await self.collections.ids_by_external(source, [external_collection_id])).get(
                external_collection_id
            )
        if collection_id is None or collection_id not in accessible:
            raise NoAccessibleCollectionError("The collection asked for does not exist or cannot be read")
        collection = (await self.collections.get_by_ids([collection_id]))[0]
        limit = _bounded(limit, _mcp_settings.MCP_LIST_LIMIT, _mcp_settings.MCP_LIST_LIMIT_CEILING)
        documents, total = await self.documents.list_in_collection(
            collection_id, limit=limit, offset=max(offset or 0, 0)
        )
        return DocumentList(
            collection_id=collection_id,
            collection_name=collection.name,
            total=total,
            documents=[
                DocumentInfo(
                    id=document.id,
                    name=document.name,
                    type=document.type,
                    status=document.status,
                    external_id=document.external_id,
                    summary=_preview(document.summary),
                    created_at=document.created_at,
                    url=document_url(collection_id, document.id),
                )
                for document in documents
            ],
        )

    async def read_document(
        self,
        user: RequestContext,
        document_id: uuid.UUID | None,
        external_document_id: str | None,
        source: str,
        first_page: int | None,
        offset: int | None,
        max_chars: int | None,
    ) -> DocumentText:
        """The text of a document from `first_page` (and `offset` characters into it) on, as much as `max_chars`
        allows: where to go on is in the answer. A document copied from Open WebUI is one page."""
        accessible = await self.collections.accessible_ids(user.user_id, user.groups)
        document = None
        if document_id is not None:
            document = await self.documents.get(document_id)
        elif external_document_id is not None:
            found = await self.documents.get_by_external_ids(source, [external_document_id])
            document = found[0] if found else None
        if document is None or document.collection_id not in accessible:
            raise NoAccessibleCollectionError("The file asked for does not exist or cannot be read")

        budget = _bounded(max_chars, _mcp_settings.MCP_READ_MAX_CHARS, _mcp_settings.MCP_READ_MAX_CHARS_CEILING)
        pages, next_page, next_offset = await self._read(
            document.id, max(first_page or 1, 1), max(offset or 0, 0), budget
        )
        return DocumentText(
            document_id=document.id,
            name=document.name,
            collection_id=document.collection_id,
            status=document.status,
            summary=document.summary,
            url=document_url(document.collection_id, document.id),
            total_pages=await self.documents.count_pages(document.id),
            pages=pages,
            next_page=next_page,
            next_offset=next_offset,
        )

    async def _read(
        self, document_id: uuid.UUID, first_page: int, offset: int, budget: int
    ) -> tuple[list[DocumentPageText], int | None, int | None]:
        pages: list[DocumentPageText] = []
        start, cursor = offset, first_page
        while True:
            batch: Sequence = await self.documents.list_pages_from(document_id, cursor, _PAGES_PER_READ)
            if not batch:
                return pages, None, None
            for page in batch:
                text = page.content[start:]
                taken = start
                start = 0
                if budget <= 0:
                    return pages, page.page_number, taken
                if len(text) > budget:
                    pages.append(DocumentPageText(page_number=page.page_number, text=text[:budget]))
                    return pages, page.page_number, taken + budget
                pages.append(DocumentPageText(page_number=page.page_number, text=text))
                budget -= len(text)
            cursor = batch[-1].page_number + 1
