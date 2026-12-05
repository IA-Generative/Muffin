"""The MCP tools that browse (#602): the collections, the documents of one, the text of a document - only what the
caller can read."""

import uuid

import pytest
from sqlalchemy import delete

from app.core.security.factory import RequestContext
from app.db import async_session_factory
from app.models.collection import Collection, CollectionSettings, CollectionVisibility
from app.models.document import Document, DocumentPage, DocumentStatus, DocumentType
from app.services import mcp_browse_service
from app.services.mcp_browse_service import McpBrowseService
from app.services.mcp_search_service import NoAccessibleCollectionError

USER = RequestContext(user_id="u", email="u@example.test", roles=[], is_admin=False)


@pytest.fixture(autouse=True)
async def cleanup():
    yield
    async with async_session_factory() as session:
        await session.execute(delete(Collection))
        await session.commit()


async def _collection(session, name, *, owner="u", description="", parent=None) -> Collection:
    collection = Collection(
        owner_id=owner,
        name=name,
        description=description,
        parent_id=parent.id if parent else None,
        visibility=CollectionVisibility.PRIVATE,
    )
    collection.settings = CollectionSettings(embedding_model="bge")
    session.add(collection)
    await session.flush()
    return collection


async def _document(session, collection, name="doc.pdf", summary=None, pages=()) -> Document:
    document = Document(
        collection_id=collection.id, name=name, type=DocumentType.FILE, summary=summary, status=DocumentStatus.INDEXED
    )
    session.add(document)
    await session.flush()
    session.add_all(
        DocumentPage(document_id=document.id, page_number=number, content=text)
        for number, text in enumerate(pages, start=1)
    )
    await session.flush()
    return document


# -- list_collections -----------------------------------------------------------------------------------


async def test_the_collections_are_listed_by_name_with_their_path_and_document_count():
    async with async_session_factory() as session:
        root = await _collection(session, "RH", description="Ressources humaines")
        leaf = await _collection(session, "Congés", parent=root)
        await _document(session, leaf, "a.pdf")
        await _document(session, leaf, "b.pdf")
        await _collection(session, "Secret", owner="someone-else")
        await session.commit()

        result = await McpBrowseService(session).list_collections(USER, None, None, None)

    assert result.total == 2
    assert [(c.name, c.path, c.document_count, c.parent_id, c.source) for c in result.collections] == [
        ("Congés", ["RH", "Congés"], 2, root.id, "muffin"),
        ("RH", ["RH"], 0, None, "muffin"),
    ]
    assert result.collections[0].url == f"http://localhost:5173/collections/{leaf.id}"


async def test_a_listing_can_be_limited_to_the_children_of_one_collection():
    async with async_session_factory() as session:
        root = await _collection(session, "RH")
        await _collection(session, "Congés", parent=root)
        await _collection(session, "Autre")
        await session.commit()
        service = McpBrowseService(session)

        children = await service.list_collections(USER, root.id, None, None)
        with pytest.raises(NoAccessibleCollectionError):
            await service.list_collections(USER, uuid.uuid4(), None, None)

    assert [c.name for c in children.collections] == ["Congés"]


async def test_the_name_of_an_ancestor_the_caller_cannot_read_is_not_given():
    async with async_session_factory() as session:
        secret = await _collection(session, "Secret", owner="someone-else")
        shared = await _collection(session, "Partagée", parent=secret)
        shared.visibility = CollectionVisibility.PUBLIC
        await session.commit()

        result = await McpBrowseService(session).list_collections(USER, None, None, None)

    (only,) = result.collections
    assert (only.path, only.parent_id) == (["Partagée"], None)


async def test_a_listing_is_cut_in_slices_and_never_over_the_ceiling(monkeypatch):
    async with async_session_factory() as session:
        for name in "abcde":
            await _collection(session, name)
        await session.commit()
        service = McpBrowseService(session)

        first = await service.list_collections(USER, None, 2, None)
        second = await service.list_collections(USER, None, 2, 2)
        monkeypatch.setattr(mcp_browse_service._mcp_settings, "MCP_LIST_LIMIT_CEILING", 3)
        capped = await service.list_collections(USER, None, 100, None)

    assert (first.total, [c.name for c in first.collections]) == (5, ["a", "b"])
    assert [c.name for c in second.collections] == ["c", "d"]
    assert len(capped.collections) == 3


# -- list_documents -------------------------------------------------------------------------------------


async def test_the_documents_of_a_collection_come_with_their_state_and_the_start_of_their_summary(monkeypatch):
    monkeypatch.setattr(mcp_browse_service._mcp_settings, "MCP_SUMMARY_PREVIEW_CHARS", 10)
    async with async_session_factory() as session:
        collection = await _collection(session, "Congés")
        document = await _document(session, collection, "a.pdf", summary="Un résumé assez long pour être coupé")
        await _document(session, collection, "b.pdf")
        await session.commit()

        result = await McpBrowseService(session).list_documents(USER, collection.id, None, "owui", None, None)

    assert (result.collection_name, result.total) == ("Congés", 2)
    first, second = result.documents
    assert (first.name, first.type, first.status, first.summary) == ("a.pdf", "file", "indexed", "Un résumé…")
    assert second.summary is None
    assert first.url == f"http://localhost:5173/collections/{collection.id}/documents/{document.id}"


async def test_the_documents_of_a_collection_can_be_asked_by_the_id_of_open_webui():
    async with async_session_factory() as session:
        copied = await _collection(session, "Procédures")
        copied.source, copied.external_id = "owui", "kb1"
        document = await _document(session, copied, "p.pdf")
        document.source, document.external_id = "owui", "kb1/f1"
        await session.commit()

        result = await McpBrowseService(session).list_documents(USER, None, "kb1", "owui", None, None)

    assert [(d.name, d.external_id) for d in result.documents] == [("p.pdf", "kb1/f1")]


async def test_the_documents_of_a_collection_the_caller_cannot_read_are_not_listed():
    async with async_session_factory() as session:
        theirs = await _collection(session, "Theirs", owner="someone-else")
        await _document(session, theirs)
        await session.commit()
        service = McpBrowseService(session)

        for arguments in ((theirs.id, None), (uuid.uuid4(), None), (None, "nope"), (None, None)):
            with pytest.raises(NoAccessibleCollectionError):
                await service.list_documents(USER, *arguments, "owui", None, None)


# -- read_document --------------------------------------------------------------------------------------


async def test_a_document_is_read_page_by_page_and_says_where_to_go_on(monkeypatch):
    async with async_session_factory() as session:
        collection = await _collection(session, "C")
        document = await _document(session, collection, "d.pdf", summary="Résumé", pages=["aaaa", "bbbb", "cccc"])
        await session.commit()
        service = McpBrowseService(session)

        whole = await service.read_document(USER, document.id, None, "owui", None, None, None)
        part = await service.read_document(USER, document.id, None, "owui", None, None, 6)
        rest = await service.read_document(USER, document.id, None, "owui", part.next_page, part.next_offset, 6)

    assert (whole.total_pages, whole.next_page, whole.next_offset, whole.summary) == (3, None, None, "Résumé")
    assert [(p.page_number, p.text) for p in whole.pages] == [(1, "aaaa"), (2, "bbbb"), (3, "cccc")]
    # Six characters: the first page and part of the second; the answer says to go on from there.
    assert [(p.page_number, p.text) for p in part.pages] == [(1, "aaaa"), (2, "bb")]
    assert (part.next_page, part.next_offset) == (2, 2)
    assert [(p.page_number, p.text) for p in rest.pages] == [(2, "bb"), (3, "cccc")] and rest.next_page is None


async def test_reading_exactly_to_the_end_leaves_nothing_to_go_on_with():
    async with async_session_factory() as session:
        collection = await _collection(session, "C")
        document = await _document(session, collection, pages=["aaaa", "bbbb"])
        await session.commit()

        result = await McpBrowseService(session).read_document(USER, document.id, None, "owui", None, None, 8)
        stopped = await McpBrowseService(session).read_document(USER, document.id, None, "owui", None, None, 4)

    assert (result.next_page, result.next_offset) == (None, None)
    assert (stopped.next_page, stopped.next_offset) == (2, 0)


async def test_a_long_page_is_given_in_slices_and_the_budget_never_goes_over_the_ceiling(monkeypatch):
    monkeypatch.setattr(mcp_browse_service._mcp_settings, "MCP_READ_MAX_CHARS_CEILING", 5)
    async with async_session_factory() as session:
        collection = await _collection(session, "C")
        document = await _document(session, collection, pages=["0123456789"])
        await session.commit()
        service = McpBrowseService(session)

        first = await service.read_document(USER, document.id, None, "owui", None, None, 1000)
        second = await service.read_document(USER, document.id, None, "owui", first.next_page, first.next_offset, 1000)

    assert (first.pages[0].text, first.next_page, first.next_offset) == ("01234", 1, 5)
    assert (second.pages[0].text, second.next_page) == ("56789", None)


async def test_a_document_is_read_by_the_id_of_open_webui_and_never_when_the_caller_cannot_read_it():
    async with async_session_factory() as session:
        mine = await _collection(session, "Mine")
        mine.source = "owui"
        copied = await _document(session, mine, "p.pdf", pages=["tout le texte"])
        copied.source, copied.external_id = "owui", "kb1/f1"
        theirs = await _collection(session, "Theirs", owner="someone-else")
        hidden = await _document(session, theirs, pages=["secret"])
        hidden.source, hidden.external_id = "owui", "kb2/f2"
        await session.commit()
        service = McpBrowseService(session)

        result = await service.read_document(USER, None, "kb1/f1", "owui", None, None, None)
        for arguments in ((hidden.id, None), (None, "kb2/f2"), (uuid.uuid4(), None), (None, "zz"), (None, None)):
            with pytest.raises(NoAccessibleCollectionError):
                await service.read_document(USER, *arguments, "owui", None, None, None)

    assert result.pages[0].text == "tout le texte"
