from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import delete, exists, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.sharing import mask_email, mask_group
from app.models.collection import (
    Collection,
    CollectionShare,
    CollectionVisibility,
    SharePermission,
    ShareStatus,
    ShareSubjectType,
)
from app.models.group import Group, ResourceSource
from app.models.index_rebuild import ACTIVE_REBUILD_STATUSES, IndexRebuild
from app.repositories.collection_repository import CollectionRepository
from app.repositories.index_rebuild_repository import IndexRebuildRepository
from app.schemas.collection_sync import CollectionSyncIn


@dataclass(frozen=True)
class CollectionSyncResult:
    collection: Collection
    created: bool
    shares_added: int
    shares_removed: int
    unknown_groups: list[str]
    shares_updated: int = 0
    # Muffin took the collection over, or is doing it (#462): it is left as it is, not what the other system has.
    skipped: bool = False


# What the worker writes as the owner of a collection whose owner has no Keycloak subject: nobody signs in as them.
UNKNOWN_OWNER_PREFIX = "owui:"


def _may_own(collection: Collection, owner_id: str) -> bool:
    """An owner nobody can sign in as (UNKNOWN_OWNER_PREFIX) never takes the place of one an administrator gave."""
    return not (owner_id.startswith(UNKNOWN_OWNER_PREFIX) and not collection.owner_id.startswith(UNKNOWN_OWNER_PREFIX))


def not_held():
    """The collections the synchronisation still owns: not taken over (#462), and with no reconstruction of their own
    index under way - the first step of taking one over, which the synchronisation must not undo."""
    return Collection.adopted_at.is_(None) & ~exists().where(
        IndexRebuild.collection_id == Collection.id, IndexRebuild.status.in_(ACTIVE_REBUILD_STATUSES)
    )


class CollectionSyncRepository:
    """The collections copied from another system (#453): made to be what that system has, never edited here."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get(self, source: ResourceSource, external_id: str) -> Collection | None:
        return await self.db.scalar(
            select(Collection)
            .where(Collection.source == source, Collection.external_id == external_id)
            .options(selectinload(Collection.settings))
        )

    async def sync(
        self,
        source: ResourceSource,
        external_id: str,
        data: CollectionSyncIn,
        pending: dict[str, tuple[str, SharePermission]] | None = None,
    ) -> CollectionSyncResult:
        """`pending`: hash of the email of each reader the other system knows by email only -> (what to show of
        it, what it lets)."""
        collection = await self.get(source, external_id)
        created = collection is None
        if collection is not None and await self.is_held(collection):
            return CollectionSyncResult(collection, False, 0, 0, [], skipped=True)
        collection = await self._write(collection, source, external_id, data)
        wanted, unknown_groups = await self._wanted_shares(source, data)
        added, removed, updated = await self._sync_shares(collection, wanted, pending or {})
        await self.db.flush()
        return CollectionSyncResult(collection, created, added, removed, unknown_groups, updated)

    async def _write(
        self, collection: Collection | None, source: ResourceSource, external_id: str, data: CollectionSyncIn
    ) -> Collection:
        """The collection itself - made if it was not there, and what the other system has of it written."""
        if collection is None:
            collection = await CollectionRepository(self.db).create(
                owner_id=data.owner_id,
                name=data.name,
                description=data.description,
                embedding_model=data.embedding_model,
            )
            collection.source, collection.external_id = source, external_id
        else:
            # Not the description: Open WebUI's only starts the copy, Muffin keeps it up to date from the summaries.
            if _may_own(collection, data.owner_id):
                collection.owner_id = data.owner_id
            collection.name = data.name
            collection.settings.embedding_model = data.embedding_model
            # Its model is the other system's, and that is what its vectors were made with: nothing to rebuild.
            collection.settings.reindex_required = False
        collection.visibility = CollectionVisibility.PUBLIC if data.public else CollectionVisibility.PRIVATE
        collection.synced_at, collection.sync_problems = datetime.now(UTC), data.vector_problems or None
        collection.external_data = data.external_data
        collection.external_created_at, collection.external_updated_at = (
            data.external_created_at,
            data.external_updated_at,
        )
        return collection

    async def _sync_shares(
        self,
        collection: Collection,
        wanted: dict[tuple[ShareSubjectType, str], tuple[str, SharePermission]],
        pending: dict[str, tuple[str, SharePermission]],
    ) -> tuple[int, int, int]:
        """The shares of the collection are exactly `wanted` (by subject) and `pending` (by the hash of an email):
        (added, removed, updated)."""
        shares = list(
            await self.db.scalars(select(CollectionShare).where(CollectionShare.collection_id == collection.id))
        )
        current = {(share.subject_type, share.subject_id): share for share in shares if share.subject_id is not None}
        # The shares made for an email, still waiting or already taken up by the person who signed in.
        invited = {share.origin_identifier_hash: share for share in shares if share.origin_identifier_hash}
        stale = [
            share
            for share in shares
            if (share.subject_type, share.subject_id) not in wanted and share.origin_identifier_hash not in pending
        ]
        if stale:
            await self.db.execute(delete(CollectionShare).where(CollectionShare.id.in_([share.id for share in stale])))
        added = [key for key in wanted if key not in current]
        invitations = [hashed for hashed in pending if hashed not in invited]
        self.db.add_all(
            [
                CollectionShare(
                    collection_id=collection.id,
                    subject_type=subject_type,
                    subject_id=subject_id,
                    status=ShareStatus.ACTIVE,
                    display_hint=wanted[(subject_type, subject_id)][0],
                    permission=wanted[(subject_type, subject_id)][1],
                )
                for subject_type, subject_id in added
            ]
            + [
                CollectionShare(
                    collection_id=collection.id,
                    subject_type=ShareSubjectType.USER,
                    status=ShareStatus.PENDING,
                    invited_identifier_hash=hashed,
                    origin_identifier_hash=hashed,
                    display_hint=pending[hashed][0],
                    permission=pending[hashed][1],
                )
                for hashed in invitations
            ]
        )
        updated = 0
        for key, share in current.items():
            if key in wanted and share.permission != wanted[key][1]:
                share.permission, updated = wanted[key][1], updated + 1
        # A share made for an email follows what the other system says of it, unless a subject says otherwise.
        for hashed, share in invited.items():
            if (
                hashed in pending
                and (share.subject_type, share.subject_id) not in wanted
                and share.permission != pending[hashed][1]
            ):
                share.permission, updated = pending[hashed][1], updated + 1
        return len(added) + len(invitations), len(stale), updated

    async def set_owner(self, collection: Collection, owner_id: str) -> None:
        """Gives a copied collection to someone who can sign in - what an administrator does for the ones whose owner
        had no Keycloak subject. The old owner has no right on it any more but those a share gives them."""
        collection.owner_id = owner_id
        await self.db.flush()

    async def is_held(self, collection: Collection) -> bool:
        return (
            collection.adopted_at is not None
            or await IndexRebuildRepository(self.db).get_active(collection.id) is not None
        )

    async def _wanted_shares(
        self, source: ResourceSource, data: CollectionSyncIn
    ) -> tuple[dict[tuple[ShareSubjectType, str], tuple[str, SharePermission]], list[str]]:
        """(subject type, subject id) -> (the hint shown for it, what it lets). A group is shared by the id Muffin
        gave its copy."""
        wanted: dict[tuple[ShareSubjectType, str], tuple[str, SharePermission]] = {
            (ShareSubjectType.USER, user.subject_id): (mask_email(user.email) if user.email else "***", user.permission)
            for user in data.user_shares
        }
        groups = {
            group.external_id: group
            for group in await self.db.scalars(
                select(Group).where(Group.source == source, Group.external_id.in_(data.group_external_ids))
            )
        }
        writing = set(data.write_group_external_ids)
        for external_id in data.group_external_ids:
            if (group := groups.get(external_id)) is not None:
                permission = SharePermission.WRITE if external_id in writing else SharePermission.READ
                wanted[(ShareSubjectType.GROUP, str(group.id))] = (mask_group(group.name), permission)
        return wanted, [external_id for external_id in data.group_external_ids if external_id not in groups]

    async def external_ids(self, source: ResourceSource) -> list[str]:
        result = await self.db.scalars(
            select(Collection.external_id).where(
                Collection.source == source, Collection.external_id.is_not(None), not_held()
            )
        )
        return list(result)

    async def delete(self, source: ResourceSource, external_id: str) -> Collection | None:
        """Drops the copy of a collection that is gone from the other system, and with it its files and chunks
        (cascade). Nothing of the other system is touched: the objects the files point to are not Muffin's."""
        collection = await self.get(source, external_id)
        if collection is not None and not await self.is_held(collection):
            await self.db.delete(collection)
            await self.db.flush()
        return collection
