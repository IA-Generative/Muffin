"""The MCP server (#467): Muffin's search offered to MCP clients, with the Keycloak the REST API uses.

Six tools, all reading only the collections the caller can read - the same as in the chat: `suggest_collections`
(which collections a question is about), `search` (the sources for a question, by sub-question, no answer), `ask`
(the same, then the answer the sources support - or none) and, to browse (#602), `list_collections`,
`list_documents` and `read_document`. None writes anything. All return structured data, with an output schema."""

import contextlib
import uuid
from contextvars import ContextVar
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import Field
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from app.core.api_keys import PREFIX
from app.core.security.factory import AllowAllAccess, RequestContext, TokenVerifier
from app.db import async_session_factory
from app.models.api_key import SCOPE_SEARCH
from app.repositories.group_repository import GroupRepository
from app.schemas.mcp import (
    AskResult,
    CollectionList,
    DocumentList,
    DocumentText,
    SearchResult,
    SuggestedCollections,
)
from app.services.api_key_service import ApiKeyRateLimitedError, ApiKeyService, InvalidApiKeyError
from app.services.mcp_browse_service import McpBrowseService
from app.services.mcp_search_service import McpSearchService

# Who is calling, set by the middleware below for the tools to read: a tool takes only what the client sends.
_caller: ContextVar[RequestContext] = ContextVar("mcp_caller")

mcp = MCPServer(
    "Muffin",
    instructions=(
        "Search the document collections you can read. `suggest_collections` tells which collections a question is "
        "about; `search` splits a question into sub-questions and returns, for each, the collections searched and "
        "the best sources, with no answer; `ask` does the same and writes the answer the sources support, or none. "
        "`list_collections`, `list_documents` and `read_document` browse what you can read and read a document."
    ),
)


@mcp.tool()
async def suggest_collections(
    query: Annotated[str, Field(description="The question or topic to find collections for", min_length=1)],
    limit: Annotated[int | None, Field(description="How many collections at most (default 5, never over 20)")] = None,
) -> SuggestedCollections:
    """The collections most likely to hold the answer to a question, from the descriptions of the collections you
    can read. No model reads the question: it is compared to the descriptions."""
    async with async_session_factory() as db:
        return await McpSearchService(db).suggest_collections(_caller.get(), query, limit)


_CONTEXT = Annotated[
    str | None,
    Field(
        description="A short summary of the conversation so far, when the question only makes sense with it. It "
        "helps to understand the question and is never searched itself"
    ),
]
_DOCUMENT_IDS = Annotated[
    list[uuid.UUID] | None,
    Field(
        description="Search only in these files. Their collections must be readable and in `collection_ids`, if given"
    ),
]
_EXTERNAL_COLLECTIONS = Annotated[
    list[str] | None,
    Field(description="Collections named by the id Open WebUI gives its knowledge base, besides `collection_ids`"),
]
_EXTERNAL_DOCUMENTS = Annotated[
    list[str] | None,
    Field(description="Files named by the id Open WebUI knows them by, `<knowledge base id>/<file id>`"),
]


@mcp.tool()
async def search(
    query: Annotated[str, Field(description="The question", min_length=1)],
    collection_ids: Annotated[
        list[uuid.UUID] | None,
        Field(description="Search only these collections. Left out, each sub-question picks its own best ones"),
    ] = None,
    model: Annotated[
        str | None, Field(description="The chat model that splits the question (default: the server's)")
    ] = None,
    max_sub_queries: Annotated[int | None, Field(description="At most this many sub-questions (default 4)")] = None,
    max_collections: Annotated[
        int | None, Field(description="At most this many collections per sub-question (default 3)")
    ] = None,
    limit: Annotated[int | None, Field(description="At most this many sources per sub-question (default 5)")] = None,
    context: _CONTEXT = None,
    document_ids: _DOCUMENT_IDS = None,
    external_collection_ids: _EXTERNAL_COLLECTIONS = None,
    external_document_ids: _EXTERNAL_DOCUMENTS = None,
) -> SearchResult:
    """Splits the question into sub-questions and, for each one, finds the best sources in the collections: passages
    of documents, questions already answered, and document summaries, with their document, page and score. Writes
    no answer."""
    async with async_session_factory() as db:
        return await McpSearchService(db).search(
            _caller.get(),
            query,
            collection_ids,
            model,
            max_sub_queries,
            max_collections,
            limit,
            context=context,
            document_ids=document_ids,
            external_collection_ids=external_collection_ids,
            external_document_ids=external_document_ids,
        )


@mcp.tool()
async def ask(
    query: Annotated[str, Field(description="The question", min_length=1)],
    context: _CONTEXT = None,
    collection_ids: Annotated[
        list[uuid.UUID] | None,
        Field(description="Search only these collections. Left out, the best ones of all those you can read"),
    ] = None,
    document_ids: _DOCUMENT_IDS = None,
    external_collection_ids: _EXTERNAL_COLLECTIONS = None,
    external_document_ids: _EXTERNAL_DOCUMENTS = None,
    model: Annotated[
        str | None, Field(description="The chat model that splits the question (default: the server's)")
    ] = None,
    answer_model: Annotated[
        str | None, Field(description="The chat model that writes the answer (default: the server's)")
    ] = None,
    max_sub_queries: Annotated[int | None, Field(description="At most this many sub-questions (default 4)")] = None,
    max_collections: Annotated[
        int | None, Field(description="At most this many collections per sub-question (default 3)")
    ] = None,
    limit: Annotated[int | None, Field(description="At most this many sources per sub-question (default 5)")] = None,
    max_sources: Annotated[
        int | None, Field(description="At most this many sources to write the answer from (default 12)")
    ] = None,
) -> AskResult:
    """Searches like `search`, then writes the answer from the sources found, and from them alone, pointing to them as
    [n]. `answer` is null when the sources do not contain it: they are returned all the same."""
    async with async_session_factory() as db:
        return await McpSearchService(db).ask(
            _caller.get(),
            query,
            collection_ids=collection_ids,
            context=context,
            document_ids=document_ids,
            external_collection_ids=external_collection_ids,
            external_document_ids=external_document_ids,
            model=model,
            answer_model=answer_model,
            max_sub_queries=max_sub_queries,
            max_collections=max_collections,
            limit=limit,
            max_sources=max_sources,
        )


@mcp.tool()
async def list_collections(
    parent_id: Annotated[
        uuid.UUID | None, Field(description="Only the collections directly in this one. Left out, all you can read")
    ] = None,
    limit: Annotated[int | None, Field(description="How many at most (default 50, never over 200)")] = None,
    offset: Annotated[int | None, Field(description="How many to skip, to read the next ones")] = None,
) -> CollectionList:
    """The collections you can read, by name, with where each sits in the tree, its description and how many documents
    it has."""
    async with async_session_factory() as db:
        return await McpBrowseService(db).list_collections(_caller.get(), parent_id, limit, offset)


@mcp.tool()
async def list_documents(
    collection_id: Annotated[uuid.UUID | None, Field(description="The collection")] = None,
    external_collection_id: Annotated[
        str | None, Field(description="The collection, by the id Open WebUI gives its knowledge base")
    ] = None,
    limit: Annotated[int | None, Field(description="How many at most (default 50, never over 200)")] = None,
    offset: Annotated[int | None, Field(description="How many to skip, to read the next ones")] = None,
) -> DocumentList:
    """The documents of a collection you can read, oldest first, with their state and the start of their summary."""
    async with async_session_factory() as db:
        return await McpBrowseService(db).list_documents(
            _caller.get(), collection_id, external_collection_id, "owui", limit, offset
        )


@mcp.tool()
async def read_document(
    document_id: Annotated[uuid.UUID | None, Field(description="The document")] = None,
    external_document_id: Annotated[
        str | None, Field(description="The document, by the id Open WebUI knows it by, `<knowledge base>/<file>`")
    ] = None,
    first_page: Annotated[int | None, Field(description="The page to start at (default 1)")] = None,
    offset: Annotated[
        int | None, Field(description="Characters of that page to skip, to go on where a call stopped")
    ] = None,
    max_chars: Annotated[
        int | None, Field(description="At most this much text (default 20000, never over 50000)")
    ] = None,
) -> DocumentText:
    """The text of a document you can read, page by page, as much as `max_chars`. When there is more, `next_page` and
    `next_offset` say where to go on."""
    async with async_session_factory() as db:
        return await McpBrowseService(db).read_document(
            _caller.get(), document_id, external_document_id, "owui", first_page, offset, max_chars
        )


class CallerMiddleware:
    """Knows the caller from their bearer token - a Keycloak access token, or a personal API key for `search` (#521),
    which does not expire in minutes - not the session cookie, which a browser sends on its own to any page - and
    refuses the request otherwise. The caller's Muffin groups are added to their token's."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request = Request(scope)
        authorization = request.headers.get("Authorization", "")
        if authorization.startswith(f"Bearer {PREFIX}"):
            await self._call_with_api_key(authorization.removeprefix("Bearer "), scope, receive, send)
            return
        open_access = isinstance(TokenVerifier, AllowAllAccess)
        try:
            if not open_access and not request.headers.get("Authorization", "").startswith("Bearer "):
                raise PermissionError
            context = TokenVerifier(request)
        except Exception:
            response = JSONResponse(
                {"error": "Not authenticated"}, status_code=401, headers={"WWW-Authenticate": "Bearer"}
            )
            await response(scope, receive, send)
            return
        async with async_session_factory() as db:
            context.groups = list(
                dict.fromkeys([*context.groups, *await GroupRepository(db).group_ids_of(context.user_id)])
            )
        token = _caller.set(context)
        try:
            await self.app(scope, receive, send)
        finally:
            _caller.reset(token)

    async def _call_with_api_key(self, key: str, scope: Scope, receive: Receive, send: Send) -> None:
        try:
            async with async_session_factory() as db:
                context = await ApiKeyService(db).authenticate(key, SCOPE_SEARCH)
        except ApiKeyRateLimitedError:
            response = JSONResponse({"error": "Too many requests"}, status_code=429, headers={"Retry-After": "60"})
            await response(scope, receive, send)
            return
        except InvalidApiKeyError:
            response = JSONResponse(
                {"error": "Not authenticated"}, status_code=401, headers={"WWW-Authenticate": "Bearer"}
            )
            await response(scope, receive, send)
            return
        # The groups of the key's owner in Muffin are already in it (ApiKeyService.authenticate).
        token = _caller.set(context)
        try:
            await self.app(scope, receive, send)
        finally:
            _caller.reset(token)


# Stateless and answering in JSON: a call is one request, with nothing to keep between two. Behind the ingress and
# the bearer token, the Host check meant for a server on a developer's machine has nothing to guard.
_app = mcp.streamable_http_app(
    streamable_http_path="/",
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)
mcp_app = CallerMiddleware(_app)


@contextlib.asynccontextmanager
async def mcp_lifespan(_app_: object):
    """Runs the server's session manager for as long as the API runs - a mounted app's own lifespan is not."""
    async with mcp.session_manager.run():
        yield
