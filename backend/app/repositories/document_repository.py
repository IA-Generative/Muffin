import uuid
from collections.abc import Sequence
from datetime import datetime
from typing import Any

from sqlalchemy import delete, func, or_, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.chunk import Chunk
from app.models.collection import Collection
from app.models.document import (
    Document,
    DocumentKind,
    DocumentPage,
    DocumentStatus,
    DocumentTable,
    DocumentTag,
    DocumentType,
    PageRegion,
    PageTextBox,
)
from app.models.document_revision import DocumentRevision
from app.models.document_tabular_profile import DocumentTabularProfile
from app.models.document_tabular_sheet import DocumentTabularSheet
from app.models.import_document import ImportDocument


def legacy_tabular_copy_key(collection_id: uuid.UUID, document_id: uuid.UUID) -> str:
    """Where the worker wrote the one Parquet copy of a tabular file before the sheets were kept (#431)."""
    return f"documents/{collection_id}/{document_id}.parquet"


class DocumentRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get(self, document_id: uuid.UUID) -> Document | None:
        result = await self.db.execute(select(Document).where(Document.id == document_id))
        return result.scalar_one_or_none()

    async def get_by_ids(self, document_ids: list[uuid.UUID]) -> Sequence[Document]:
        if not document_ids:
            return []
        result = await self.db.execute(select(Document).where(Document.id.in_(document_ids)))
        return result.scalars().all()

    async def get_by_external_ids(self, source: str, external_ids: Sequence[str]) -> Sequence[Document]:
        """The files copied from another system (#453), by their id there (`<knowledge base>/<file>`)."""
        if not external_ids:
            return []
        result = await self.db.execute(
            select(Document).where(Document.source == source, Document.external_id.in_(external_ids))
        )
        return result.scalars().all()

    async def get_with_collection(self, document_id: uuid.UUID) -> Document | None:
        result = await self.db.execute(
            select(Document).where(Document.id == document_id).options(selectinload(Document.collection))
        )
        return result.scalar_one_or_none()

    async def get_with_suggestion(self, document_id: uuid.UUID) -> Document | None:
        result = await self.db.execute(
            select(Document)
            .where(Document.id == document_id)
            .options(selectinload(Document.collection), selectinload(Document.suggested_collection))
        )
        return result.scalar_one_or_none()

    async def list_to_file(self, user_id: str) -> Sequence[Document]:
        """Files this user uploaded (§122) that still need filing into a permanent collection:
        still sitting in a temporary (conversation-scoped) collection, or - an edge case worth
        surfacing rather than hiding - ended up in a collection this user no longer owns (e.g.
        ownership changed since). Always includes a dismissed file too (§ Document.
        filing_dismissed only suppresses the chat notification, not this review page - the file
        is still genuinely unfiled either way)."""
        result = await self.db.execute(
            select(Document)
            .join(Document.collection)
            .where(
                Document.added_by_user_id == user_id,
                or_(Collection.is_temporary.is_(True), Collection.owner_id != user_id),
            )
            .options(selectinload(Document.collection), selectinload(Document.suggested_collection))
            .order_by(Document.created_at.desc())
        )
        return result.scalars().all()

    async def get_in_collection(self, collection_id: uuid.UUID, document_id: uuid.UUID) -> Document | None:
        result = await self.db.execute(
            select(Document).where(Document.id == document_id, Document.collection_id == collection_id)
        )
        return result.scalar_one_or_none()

    async def get_in_collection_with_tags(self, collection_id: uuid.UUID, document_id: uuid.UUID) -> Document | None:
        result = await self.db.execute(
            select(Document)
            .where(Document.id == document_id, Document.collection_id == collection_id)
            .options(selectinload(Document.tags))
        )
        return result.scalar_one_or_none()

    async def list_pages(self, document_id: uuid.UUID) -> Sequence[DocumentPage]:
        result = await self.db.execute(
            select(DocumentPage).where(DocumentPage.document_id == document_id).order_by(DocumentPage.page_number)
        )
        return result.scalars().all()

    async def list_pages_page(
        self, document_id: uuid.UUID, *, limit: int, offset: int
    ) -> tuple[Sequence[DocumentPage], int]:
        total = await self.db.scalar(
            select(func.count()).select_from(DocumentPage).where(DocumentPage.document_id == document_id)
        )
        result = await self.db.execute(
            select(DocumentPage)
            .where(DocumentPage.document_id == document_id)
            .order_by(DocumentPage.page_number)
            .limit(limit)
            .offset(offset)
        )
        return result.scalars().all(), total or 0

    async def list_chunks(self, document_id: uuid.UUID) -> Sequence[Chunk]:
        result = await self.db.execute(select(Chunk).where(Chunk.document_id == document_id).order_by(Chunk.index))
        return result.scalars().all()

    async def get_chunk(self, document_id: uuid.UUID, chunk_id: uuid.UUID) -> Chunk | None:
        """A chunk of this document - one of another document is not found, whatever its id."""
        result = await self.db.execute(select(Chunk).where(Chunk.id == chunk_id, Chunk.document_id == document_id))
        return result.scalar_one_or_none()

    async def list_tags(self, document_id: uuid.UUID) -> list[str]:
        result = await self.db.execute(select(DocumentTag.tag).where(DocumentTag.document_id == document_id))
        return sorted(result.scalars().all())

    async def list_pages_from(self, document_id: uuid.UUID, first_page: int, limit: int) -> Sequence[DocumentPage]:
        """The pages of a document from this one on, in order - to read it a few at a time."""
        result = await self.db.execute(
            select(DocumentPage)
            .where(DocumentPage.document_id == document_id, DocumentPage.page_number >= first_page)
            .order_by(DocumentPage.page_number)
            .limit(limit)
        )
        return result.scalars().all()

    async def list_in_collection(
        self, collection_id: uuid.UUID, *, limit: int, offset: int
    ) -> tuple[Sequence[Document], int]:
        """A slice of the documents of a collection, oldest first, and how many there are in all."""
        total = await self.db.scalar(
            select(func.count()).select_from(Document).where(Document.collection_id == collection_id)
        )
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id == collection_id)
            .order_by(Document.created_at, Document.name)
            .limit(limit)
            .offset(offset)
        )
        return result.scalars().all(), total or 0

    async def counts_by_collection(self, collection_ids: Sequence[uuid.UUID]) -> dict[uuid.UUID, int]:
        if not collection_ids:
            return {}
        result = await self.db.execute(
            select(Document.collection_id, func.count())
            .where(Document.collection_id.in_(collection_ids))
            .group_by(Document.collection_id)
        )
        return {collection_id: count for collection_id, count in result.all()}

    async def count_pages(self, document_id: uuid.UUID) -> int:
        return (
            await self.db.scalar(
                select(func.count()).select_from(DocumentPage).where(DocumentPage.document_id == document_id)
            )
        ) or 0

    async def get_page(self, document_id: uuid.UUID, page_number: int) -> DocumentPage | None:
        result = await self.db.execute(
            select(DocumentPage).where(
                DocumentPage.document_id == document_id,
                DocumentPage.page_number == page_number,
            )
        )
        return result.scalar_one_or_none()

    async def list_by_collection(self, collection_id: uuid.UUID) -> Sequence[Document]:
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id == collection_id)
            .options(selectinload(Document.suggested_collection))
            .order_by(Document.created_at)
        )
        return result.scalars().all()

    async def list_failed(self, collection_ids: Sequence[uuid.UUID]) -> Sequence[Document]:
        """The documents of these collections whose processing ended in error (or was cancelled), oldest
        first - what a relaunch in bulk takes up again."""
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id.in_(collection_ids), Document.status == DocumentStatus.ERROR)
            .order_by(Document.created_at, Document.id)
        )
        return result.scalars().all()

    async def list_failed_of_import(self, import_id: uuid.UUID) -> Sequence[Document]:
        """Same, for the documents a ZIP import created."""
        result = await self.db.execute(
            select(Document)
            .join(ImportDocument, ImportDocument.document_id == Document.id)
            .where(ImportDocument.import_id == import_id, Document.status == DocumentStatus.ERROR)
            .order_by(Document.created_at, Document.id)
        )
        return result.scalars().all()

    async def list_living_by_collections(self, collection_ids: Sequence[uuid.UUID]) -> Sequence[Document]:
        """Every living document (#166) of these collections - what an edit request can target."""
        if not collection_ids:
            return []
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id.in_(collection_ids), Document.kind == DocumentKind.LIVING)
            .order_by(Document.name)
        )
        return result.scalars().all()

    async def list_summaries_by_collection(self, collection_id: uuid.UUID) -> Sequence[str]:
        result = await self.db.scalars(
            select(Document.summary)
            .where(Document.collection_id == collection_id, Document.summary.is_not(None))
            .order_by(Document.created_at)
        )
        return result.all()

    async def list_refs_by_collection(self, collection_id: uuid.UUID) -> Sequence[tuple[uuid.UUID, str]]:
        result = await self.db.execute(
            select(Document.id, Document.name)
            .where(Document.collection_id == collection_id)
            .order_by(Document.created_at)
        )
        return [(row.id, row.name) for row in result]

    async def create_file(
        self,
        collection_id: uuid.UUID,
        name: str,
        storage_key: str,
        added_by_user_id: str | None = None,
        added_by_display: str | None = None,
        kind: DocumentKind = DocumentKind.STANDARD,
        content_hash: str | None = None,
    ) -> Document:
        document = Document(
            collection_id=collection_id,
            name=name,
            type=DocumentType.FILE,
            kind=kind,
            storage_key=storage_key,
            content_hash=content_hash,
            added_by_user_id=added_by_user_id,
            added_by_display=added_by_display,
        )
        self.db.add(document)
        await self.db.flush()
        return document

    async def find_by_hash(self, collection_id: uuid.UUID, content_hash: str) -> Document | None:
        """The document of this collection with this file hash (#300) - the oldest, if several."""
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id == collection_id, Document.content_hash == content_hash)
            .order_by(Document.created_at)
            .limit(1)
        )
        return result.scalar_one_or_none()

    async def find_url(self, collection_id: uuid.UUID, url: str) -> Document | None:
        """The document of this collection added from this very URL (#300)."""
        result = await self.db.execute(
            select(Document)
            .where(Document.collection_id == collection_id, Document.type == DocumentType.URL, Document.name == url)
            .order_by(Document.created_at)
            .limit(1)
        )
        return result.scalar_one_or_none()

    async def create_url(self, collection_id: uuid.UUID, url: str) -> Document:
        document = Document(collection_id=collection_id, name=url, type=DocumentType.URL)
        self.db.add(document)
        await self.db.flush()
        return document

    async def list_rustfs_keys_for_document(self, document_id: uuid.UUID) -> list[str]:
        document = await self.get(document_id)
        # A document copied from another system (#453) has its file in a bucket they share: it is still theirs.
        keys = [document.storage_key] if document and document.storage_key and document.external_id is None else []
        # A living document's past revisions each own a file (a restore re-uses an older one's
        # key, hence the dedupe) - all of them go away with the document.
        revision_keys = await self.db.scalars(
            select(DocumentRevision.storage_key).where(DocumentRevision.document_id == document_id)
        )
        keys.extend(revision_keys.all())
        keys = list(dict.fromkeys(keys))
        screenshots = await self.db.scalars(
            select(DocumentPage.screenshot).where(
                DocumentPage.document_id == document_id,
                DocumentPage.screenshot.is_not(None),
            )
        )
        keys.extend(screenshots.all())
        # The typed copies of a tabular file's sheets (#431), and the single copy that was written before there were
        # sheets - never deleted until now. Deleting a key that is not there is harmless.
        copies = await self.db.scalars(
            select(DocumentTabularSheet.parquet_key).where(
                DocumentTabularSheet.document_id == document_id, DocumentTabularSheet.parquet_key.is_not(None)
            )
        )
        keys.extend(copies.all())
        if document is not None and await self.get_tabular_profile(document_id) is not None:
            keys.append(legacy_tabular_copy_key(document.collection_id, document_id))
        return keys

    async def list_chunk_ids(self, document_id: uuid.UUID) -> list[uuid.UUID]:
        """Returns the chunk ids of a document - needed to delete their Qdrant embeddings
        alongside the document itself (see vector_store.delete_document_embeddings), before the
        Postgres rows go away and those ids can't be looked up anymore."""
        result = await self.db.scalars(select(Chunk.id).where(Chunk.document_id == document_id))
        return list(result.all())

    async def delete(self, document: Document) -> None:
        await self.db.delete(document)

    async def clear_content(self, document_id: uuid.UUID) -> list[str]:
        """Wipes this document's pages/chunks before reprocessing - add_page/
        add_chunk are pure inserts, so without this a reindex would duplicate
        content instead of replacing it. Returns the screenshot keys being
        cleared, so the caller can delete those now-orphaned RustFS objects."""
        screenshots = await self.db.scalars(
            select(DocumentPage.screenshot).where(
                DocumentPage.document_id == document_id,
                DocumentPage.screenshot.is_not(None),
            )
        )
        keys = list(screenshots.all())
        await self.db.execute(delete(DocumentPage).where(DocumentPage.document_id == document_id))
        await self.db.execute(delete(Chunk).where(Chunk.document_id == document_id))
        return keys

    async def update_status(
        self,
        document: Document,
        status: DocumentStatus,
        progress: int | None,
        summary: str | None,
    ) -> None:
        document.status = status
        if progress is not None:
            document.progress = progress
        if summary is not None:
            document.summary = summary

    async def set_summary(self, document: Document, summary: str, pages: list[list[int]] | None = None) -> None:
        document.summary = summary
        document.summary_pages = pages or None

    async def set_error(self, document: Document, error: str) -> None:
        document.error = error

    async def set_filing_suggestion(self, document: Document, collection_id: uuid.UUID, score: float) -> None:
        document.suggested_collection_id = collection_id
        document.suggested_collection_score = score

    async def set_filing_candidates(self, document: Document, candidates: list[dict[str, Any]]) -> None:
        document.filing_candidates = candidates

    async def set_filing_dismissed(self, document: Document) -> None:
        document.filing_dismissed = True

    async def try_acquire_lock(
        self, document_id: uuid.UUID, *, user_id: str, display: str, token: str, now: datetime, expires_at: datetime
    ) -> bool:
        """Atomic compare-and-set: the UPDATE only matches an unlocked (or expired) document, so
        two concurrent acquisitions can't both win. Returns whether this caller got the lock."""
        result = await self.db.execute(
            update(Document)
            .where(
                Document.id == document_id,
                or_(Document.lock_expires_at.is_(None), Document.lock_expires_at <= now),
            )
            .values(lock_token=token, locked_by_user_id=user_id, locked_by_display=display, lock_expires_at=expires_at)
            .execution_options(synchronize_session=False)
        )
        return result.rowcount == 1

    async def renew_lock(self, document_id: uuid.UUID, *, token: str, now: datetime, expires_at: datetime) -> bool:
        """Extends the lock only if the caller still holds a live one - a lock that already
        expired (and may have been taken by someone else since) can't be resurrected."""
        result = await self.db.execute(
            update(Document)
            .where(Document.id == document_id, Document.lock_token == token, Document.lock_expires_at > now)
            .values(lock_expires_at=expires_at)
            .execution_options(synchronize_session=False)
        )
        return result.rowcount == 1

    async def clear_lock(self, document: Document) -> None:
        document.lock_token = None
        document.locked_by_user_id = None
        document.locked_by_display = None
        document.lock_expires_at = None

    async def set_current_file(self, document: Document, storage_key: str) -> None:
        """Points a living document at a new revision's file and resets it for reprocessing -
        the caller clears its pages/chunks/embeddings and re-enqueues processing, same division
        of labour as move_to_collection."""
        document.storage_key = storage_key
        # The file changed: its hash is no longer the document's. The worker hashes the new file when it
        # processes it (#300), before looking for results to reuse.
        document.content_hash = None
        document.status = DocumentStatus.PENDING
        document.progress = 0
        document.summary = None
        document.error = None

    async def move_to_collection(self, document: Document, collection_id: uuid.UUID) -> None:
        """Re-homes a document into a different collection in place - keeps its id stable (so
        anything that already cited it, e.g. a run's citations, keeps resolving) rather than
        deleting and recreating it. Chunks/pages are cleared and its status reset to PENDING;
        the caller is responsible for actually re-enqueueing processing and cleaning up the old
        collection's Qdrant embeddings, same division of labour as DocumentUploadService.reprocess."""
        document.collection_id = collection_id
        document.status = DocumentStatus.PENDING
        document.progress = 0
        document.summary = None

    async def upsert_tabular_profile(
        self,
        document_id: uuid.UUID,
        row_count: int,
        column_count: int,
        format_: str,
        columns: list[dict[str, Any]],
        sample_rows: list[dict[str, Any]],
        measures: list[str] | None = None,
        dimensions: list[str] | None = None,
        text_columns: list[str] | None = None,
        analysis_version: int | None = None,
    ) -> DocumentTabularProfile:
        """Insert or replace the tabular profile for a document. A reindex
        would call this again with fresh stats - we replace rather than
        error on the unique constraint."""
        existing = await self.db.scalar(
            select(DocumentTabularProfile).where(DocumentTabularProfile.document_id == document_id)
        )
        if existing is not None:
            existing.row_count = row_count
            existing.column_count = column_count
            existing.format = format_
            existing.columns = columns
            existing.sample_rows = sample_rows
            existing.measures = measures or []
            existing.dimensions = dimensions or []
            existing.text_columns = text_columns or []
            existing.analysis_version = analysis_version
            return existing
        profile = DocumentTabularProfile(
            document_id=document_id,
            row_count=row_count,
            column_count=column_count,
            format=format_,
            columns=columns,
            sample_rows=sample_rows,
            measures=measures or [],
            dimensions=dimensions or [],
            text_columns=text_columns or [],
            analysis_version=analysis_version,
        )
        self.db.add(profile)
        await self.db.flush()
        return profile

    async def replace_tabular_sheets(self, document_id: uuid.UUID, sheets: Sequence[dict[str, Any]]) -> None:
        """The sheets of the file (#431), in place of what it had - sent whole by the worker, so an analysis run
        twice (#299) or a file that lost sheets leaves exactly what the last one found."""
        await self.db.execute(delete(DocumentTabularSheet).where(DocumentTabularSheet.document_id == document_id))
        self.db.add_all(DocumentTabularSheet(document_id=document_id, **sheet) for sheet in sheets)
        await self.db.flush()

    async def list_tabular_sheets(self, document_id: uuid.UUID) -> Sequence[DocumentTabularSheet]:
        result = await self.db.execute(
            select(DocumentTabularSheet)
            .where(DocumentTabularSheet.document_id == document_id)
            .order_by(DocumentTabularSheet.index)
        )
        return result.scalars().all()

    async def get_tabular_profile(self, document_id: uuid.UUID) -> DocumentTabularProfile | None:
        result = await self.db.execute(
            select(DocumentTabularProfile).where(DocumentTabularProfile.document_id == document_id)
        )
        return result.scalar_one_or_none()

    async def list_tabular_documents(self, collection_id: uuid.UUID) -> list[tuple[Document, DocumentTabularProfile]]:
        """Returns (document, profile) pairs for every document in the collection that has a
        tabular profile - i.e. the ones the research agent can query with DuckDB."""
        result = await self.db.execute(
            select(Document, DocumentTabularProfile)
            .join(
                DocumentTabularProfile,
                DocumentTabularProfile.document_id == Document.id,
            )
            .where(Document.collection_id == collection_id)
            .order_by(Document.created_at)
        )
        return [(doc, profile) for doc, profile in result.all()]

    async def replace_tags(self, document: Document, tags: list[str]) -> None:
        # Adds directly rather than assigning `document.tags = [...]`: that
        # relationship isn't eager-loaded by `get()`, and reassigning it would
        # need SQLAlchemy to lazy-load the current collection first, which
        # can't happen outside a greenlet in async mode.
        await self.db.execute(delete(DocumentTag).where(DocumentTag.document_id == document.id))
        self.db.add_all([DocumentTag(document_id=document.id, tag=tag) for tag in dict.fromkeys(tags)])

    async def add_page(
        self,
        document_id: uuid.UUID,
        page_number: int,
        content: str,
        screenshot: str | None,
    ) -> DocumentPage:
        """An upsert on (document, page number): writing a page again - a task run twice (#299) -
        replaces it instead of adding a second copy."""
        statement = (
            insert(DocumentPage)
            .values(document_id=document_id, page_number=page_number, content=content, screenshot=screenshot)
            .on_conflict_do_update(
                constraint="uq_document_pages_document_page",
                set_={"content": content, "screenshot": screenshot},
            )
            .returning(DocumentPage)
        )
        result = await self.db.execute(statement, execution_options={"populate_existing": True})
        return result.scalar_one()

    async def replace_text_boxes(self, page_id: uuid.UUID, boxes: Sequence[dict]) -> None:
        """The page's lines and words (#350), in place of what it had: written again with the page - a task run
        twice, #299 - they replace the first ones instead of adding a second copy."""
        await self.db.execute(delete(PageTextBox).where(PageTextBox.document_page_id == page_id))
        self.db.add_all(
            PageTextBox(document_page_id=page_id, position=position, **box) for position, box in enumerate(boxes)
        )
        await self.db.flush()

    async def list_text_boxes(self, page_id: uuid.UUID) -> Sequence[PageTextBox]:
        result = await self.db.execute(
            select(PageTextBox).where(PageTextBox.document_page_id == page_id).order_by(PageTextBox.position)
        )
        return result.scalars().all()

    async def replace_regions(self, page_id: uuid.UUID, regions: Sequence[dict]) -> list[PageRegion]:
        """The page's layout (#409), in place of what it had - sent in reading order, which is kept as `position`.
        Written again with the page, a task run twice (#299) replaces it instead of adding a second copy. Gives the
        regions written, for the tables to be tied to them."""
        await self.db.execute(delete(PageRegion).where(PageRegion.document_page_id == page_id))
        created = [
            PageRegion(document_page_id=page_id, position=position, **region) for position, region in enumerate(regions)
        ]
        self.db.add_all(created)
        await self.db.flush()
        return created

    async def replace_tables(self, page_id: uuid.UUID, tables: Sequence[dict], regions: Sequence[PageRegion]) -> None:
        """The tables read on the page (#410), in place of what it had. Each is tied to the region it was read from -
        `region_position`, among `regions` - which then points back at it."""
        # The regions that pointed at the old tables are let go first, or the session would keep the stale link.
        await self.db.execute(
            update(PageRegion)
            .where(PageRegion.document_page_id == page_id, PageRegion.table_id.is_not(None))
            .values(table_id=None)
            .execution_options(synchronize_session="fetch")
        )
        await self.db.execute(delete(DocumentTable).where(DocumentTable.document_page_id == page_id))
        by_position = {region.position: region for region in regions}
        written: list[tuple[DocumentTable, int | None]] = []
        for table in tables:
            fields = {key: value for key, value in table.items() if key != "region_position"}
            row = DocumentTable(document_page_id=page_id, **fields)
            self.db.add(row)
            written.append((row, table.get("region_position")))
        await self.db.flush()
        for row, position in written:
            region = by_position.get(position) if position is not None else None
            if region is not None:
                region.table_id = row.id
        await self.db.flush()

    async def list_tables(self, page_id: uuid.UUID) -> Sequence[DocumentTable]:
        result = await self.db.execute(
            select(DocumentTable).where(DocumentTable.document_page_id == page_id).order_by(DocumentTable.rank)
        )
        return result.scalars().all()

    async def list_document_tables(self, document_id: uuid.UUID) -> list[tuple[DocumentTable, int]]:
        """The tables of a document with the page each is on, in page then reading order."""
        result = await self.db.execute(
            select(DocumentTable, DocumentPage.page_number)
            .join(DocumentPage, DocumentTable.document_page_id == DocumentPage.id)
            .where(DocumentPage.document_id == document_id)
            .order_by(DocumentPage.page_number, DocumentTable.rank)
        )
        return [(table, number) for table, number in result.all()]

    async def get_table(self, document_id: uuid.UUID, page_number: int, rank: int) -> DocumentTable | None:
        """A table of this document - one of another document is not found, whatever its page and rank."""
        result = await self.db.execute(
            select(DocumentTable)
            .join(DocumentPage, DocumentTable.document_page_id == DocumentPage.id)
            .where(
                DocumentPage.document_id == document_id,
                DocumentPage.page_number == page_number,
                DocumentTable.rank == rank,
            )
        )
        return result.scalar_one_or_none()

    async def list_regions(self, page_id: uuid.UUID) -> Sequence[PageRegion]:
        result = await self.db.execute(
            select(PageRegion).where(PageRegion.document_page_id == page_id).order_by(PageRegion.position)
        )
        return result.scalars().all()

    async def list_document_regions(
        self, document_id: uuid.UUID, *, page_number: int | None = None, types: Sequence[str] | None = None
    ) -> list[tuple[PageRegion, int]]:
        """The regions of a document's pages with the page each is on, in page then reading order - of one page, and
        of some types, when asked."""
        statement = (
            select(PageRegion, DocumentPage.page_number)
            .join(DocumentPage, PageRegion.document_page_id == DocumentPage.id)
            .where(DocumentPage.document_id == document_id)
            .order_by(DocumentPage.page_number, PageRegion.position)
        )
        if page_number is not None:
            statement = statement.where(DocumentPage.page_number == page_number)
        if types:
            statement = statement.where(PageRegion.type.in_(types))
        result = await self.db.execute(statement)
        return [(region, number) for region, number in result.all()]

    async def prune_pages(self, document_id: uuid.UUID, keep: int) -> list[str]:
        """Drops the pages after the first `keep`: what a previous, longer extraction left behind.
        Returns their screenshot keys, now orphaned in RustFS."""
        result = await self.db.execute(
            delete(DocumentPage)
            .where(DocumentPage.document_id == document_id, DocumentPage.page_number > keep)
            .returning(DocumentPage.screenshot)
        )
        return [key for key in result.scalars().all() if key]

    async def add_chunk(
        self,
        document_id: uuid.UUID,
        index: int,
        text: str,
        token_count: int,
        extras: dict[str, Any] | None,
    ) -> Chunk:
        """An upsert on (document, position), which keeps the chunk's id - the one its vector in
        Qdrant and the QA pairs that point at it carry - when the same chunking runs again (#299)."""
        statement = (
            insert(Chunk)
            .values(document_id=document_id, index=index, text=text, token_count=token_count, extras=extras)
            .on_conflict_do_update(
                constraint="uq_chunks_document_index",
                set_={"text": text, "token_count": token_count, "extras": extras},
            )
            .returning(Chunk)
        )
        result = await self.db.execute(statement, execution_options={"populate_existing": True})
        return result.scalar_one()

    async def prune_chunks(self, document_id: uuid.UUID, keep: int) -> list[uuid.UUID]:
        """Drops the chunks after the first `keep`: what a previous run that cut the document into more
        left behind. Returns their ids, whose vectors are still to remove."""
        result = await self.db.execute(
            delete(Chunk).where(Chunk.document_id == document_id, Chunk.index >= keep).returning(Chunk.id)
        )
        return list(result.scalars().all())
