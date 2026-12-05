"""Open WebUI's REST API, read-only (#453): what the synchronisation lists to copy into Muffin.

Written against Open WebUI 0.12.5 (docs/owui-test-instance.md): the users, the knowledge bases and their files
are paginated (`?page=N`, an empty page is the end), the groups are not. A transient failure - the network, a
429 or a 5xx - is tried again with a growing pause; any other error status fails at once, with the response in
the message, since trying again would not change it (a wrong key, a route this version does not have).
"""

import time
from collections.abc import Callable, Iterator
from typing import Any

import httpx
from loguru import logger
from pydantic import BaseModel, ConfigDict, Field

from app.config import settings

_RETRYABLE_STATUS = {429, 500, 502, 503, 504}


class OwuiError(Exception):
    """Open WebUI could not be read: the message says which call and why."""


class _Model(BaseModel):
    # Open WebUI sends far more than the synchronisation needs, and adds fields from one version to the next.
    model_config = ConfigDict(extra="ignore")


class OwuiAccessGrant(_Model):
    """One line of a resource's `access_grants`: who may do what. `principal_id` is `*` for everyone."""

    principal_type: str
    principal_id: str
    permission: str


class OwuiUser(_Model):
    id: str
    email: str
    name: str
    role: str = "user"
    # {provider: {"sub": ...}} for a user who signed in through an identity provider, null for a local account.
    oauth: dict[str, Any] | None = None

    @property
    def keycloak_sub(self) -> str | None:
        """The Keycloak subject of the user - what Muffin knows them by - if they signed in through it."""
        for identity in (self.oauth or {}).values():
            if isinstance(identity, dict) and identity.get("sub"):
                return str(identity["sub"])
        return None


class OwuiGroup(_Model):
    # Unlike the rest, a group keeps what Open WebUI sends beyond these fields (its permissions, data, dates...): Muffin
    # stores it whole, so that copying the group loses nothing.
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    description: str | None = None
    user_id: str | None = None
    parent_group_id: str | None = None


class OwuiFile(_Model):
    # Whatever else Open WebUI sends is kept: the synchronisation copies the object whole.
    model_config = ConfigDict(extra="allow")

    id: str
    user_id: str | None = None
    filename: str
    hash: str | None = None
    # Where Open WebUI keeps the file, `s3://<bucket>/<key>` with its S3 storage. Only a single file's route gives it.
    path: str | None = None
    meta: dict[str, Any] = Field(default_factory=dict)
    created_at: int | None = None
    updated_at: int | None = None


class OwuiKnowledge(_Model):
    model_config = ConfigDict(extra="allow")

    id: str
    user_id: str
    name: str
    description: str | None = None
    access_grants: list[OwuiAccessGrant] = Field(default_factory=list)
    # Only what one knowledge base's own route gives, enough to know it has any: Open WebUI sends null when there
    # are none, or when the listing leaves them out.
    files: list[dict[str, Any]] | None = None
    created_at: int | None = None
    updated_at: int | None = None


class OwuiClient:
    def __init__(
        self,
        base_url: str | None = None,
        api_key: str | None = None,
        *,
        transport: httpx.BaseTransport | None = None,
        max_attempts: int = 4,
        backoff_seconds: float = 1.0,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._client = httpx.Client(
            base_url=(base_url or settings.OWUI_BASE_URL).rstrip("/"),
            headers={"Authorization": f"Bearer {api_key or settings.OWUI_API_KEY}"},
            timeout=60.0,
            transport=transport,
        )
        self._max_attempts = max_attempts
        self._backoff_seconds = backoff_seconds
        self._sleep = sleep

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        for attempt in range(1, self._max_attempts + 1):
            try:
                response = self._client.get(path, params=params)
            except httpx.TransportError as error:
                failure = f"{type(error).__name__}: {error}"
            else:
                if response.status_code not in _RETRYABLE_STATUS:
                    if response.is_error:
                        raise OwuiError(f"GET {path} -> {response.status_code}: {response.text[:200]}")
                    return response.json()
                failure = f"status {response.status_code}"
            if attempt == self._max_attempts:
                raise OwuiError(f"GET {path} failed after {attempt} attempts ({failure})")
            pause = self._backoff_seconds * 2 ** (attempt - 1)
            logger.warning(
                "GET {} failed ({}), attempt {}/{}: again in {}s", path, failure, attempt, self._max_attempts, pause
            )
            self._sleep(pause)
        raise AssertionError("unreachable")

    def _pages(self, path: str, key: str) -> Iterator[list[dict]]:
        """The pages of a paginated listing, one list per page; `key` is where the page holds its items."""
        page = 1
        while True:
            items = self._get(path, {"page": page})[key]
            if not items:
                return
            yield items
            page += 1

    def users(self) -> Iterator[OwuiUser]:
        for items in self._pages("/api/v1/users/", "users"):
            yield from (OwuiUser.model_validate(item) for item in items)

    def groups(self) -> list[OwuiGroup]:
        return [OwuiGroup.model_validate(item) for item in self._get("/api/v1/groups/")]

    def group(self, group_id: str) -> OwuiGroup:
        return OwuiGroup.model_validate(self._get(f"/api/v1/groups/id/{group_id}"))

    def user(self, user_id: str) -> OwuiUser:
        return OwuiUser.model_validate(self._get(f"/api/v1/users/{user_id}"))

    def group_members(self, group_id: str) -> Iterator[OwuiUser]:
        """The users of the group itself, not through one of its sub-groups, with what they signed in with.

        Not `/users/?group_id=`: Open WebUI 0.12.5 accepts that filter and returns every user all the same."""
        for user_id in self.group_member_ids(group_id):
            yield self.user(user_id)

    def group_member_ids(self, group_id: str) -> list[str]:
        """The users that belong to the group itself, not through one of its sub-groups."""
        return self._get(f"/api/v1/groups/id/{group_id}/export")["user_ids"]

    def file(self, file_id: str) -> OwuiFile:
        return OwuiFile.model_validate(self._get(f"/api/v1/files/{file_id}"))

    def file_text(self, file_id: str) -> str:
        """The text Open WebUI extracted from the whole file - one string, no page boundary."""
        return self._get(f"/api/v1/files/{file_id}/data/content")["content"] or ""

    def knowledge(self, knowledge_id: str) -> OwuiKnowledge:
        return OwuiKnowledge.model_validate(self._get(f"/api/v1/knowledge/{knowledge_id}"))

    def embedding_model(self) -> str:
        """The model Open WebUI makes its vectors with."""
        return self._get("/api/v1/retrieval/embedding")["RAG_EMBEDDING_MODEL"]

    def knowledge_bases(self) -> Iterator[OwuiKnowledge]:
        for items in self._pages("/api/v1/knowledge/", "items"):
            yield from (OwuiKnowledge.model_validate(item) for item in items)

    def knowledge_files(self, knowledge_id: str) -> Iterator[OwuiFile]:
        for items in self._pages(f"/api/v1/knowledge/{knowledge_id}/files", "items"):
            yield from (OwuiFile.model_validate(item) for item in items)
