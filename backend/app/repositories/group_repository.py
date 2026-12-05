import uuid
from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import delete, func, or_, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.collection import CollectionShare, ShareSubjectType
from app.models.group import Group, GroupMember, MemberStatus, ResourceSource
from app.models.token_usage import UserProfile


@dataclass(frozen=True)
class GroupSyncResult:
    group: Group
    created: bool
    members_added: int
    members_removed: int
    pending_members: int = 0
    # The group is Muffin's now: nothing was written.
    skipped: bool = False


class GroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def active_user_ids(self, group_id: uuid.UUID) -> list[str]:
        """The people in a group who have signed in - the ones a notification can reach."""
        result = await self.db.scalars(
            select(GroupMember.user_id).where(
                GroupMember.group_id == group_id, GroupMember.status == MemberStatus.ACTIVE
            )
        )
        return [user_id for user_id in result if user_id]

    async def group_ids_of(self, user_id: str) -> list[str]:
        """The groups a user is in here, as what a share points to (a group's id): the ones they are a member of and
        every group above them, whose shares reach them too."""
        tree = (
            select(Group.id, Group.parent_id)
            .join(GroupMember, GroupMember.group_id == Group.id)
            .where(GroupMember.user_id == user_id, GroupMember.status == MemberStatus.ACTIVE)
            .cte("tree", recursive=True)
        )
        tree = tree.union(select(Group.id, Group.parent_id).join(tree, Group.id == tree.c.parent_id))
        return [str(group_id) for group_id in await self.db.scalars(select(tree.c.id))]

    async def ancestor_ids(self, group_id: uuid.UUID) -> set[uuid.UUID]:
        """The group and every group above it: what a new parent must not be among, or the groups would loop."""
        chain = select(Group.id, Group.parent_id).where(Group.id == group_id).cte("chain", recursive=True)
        chain = chain.union(select(Group.id, Group.parent_id).join(chain, Group.id == chain.c.parent_id))
        return set(await self.db.scalars(select(chain.c.id)))

    async def _get_external(self, source: ResourceSource, external_id: str) -> Group | None:
        return await self.db.scalar(select(Group).where(Group.source == source, Group.external_id == external_id))

    async def sync_external(
        self,
        source: ResourceSource,
        external_id: str,
        name: str,
        description: str,
        member_ids: list[str],
        *,
        owner_id: str | None = None,
        parent_external_id: str | None = None,
        pending: dict[str, str] | None = None,
        external_data: dict | None = None,
    ) -> GroupSyncResult:
        """Makes the copy of a group of the other system what that system has: created if it was not there,
        renamed if it changed, its members exactly `member_ids`, its invitations exactly `pending` (hash of an
        email -> what to show of it), and under the copy of the group it sits in there once that one exists."""
        group = await self._get_external(source, external_id)
        if group is not None and group.adopted_at is not None:
            # Muffin took it over (#595): what it holds is its own now, whatever the other system says.
            return GroupSyncResult(group, False, 0, 0, skipped=True)
        created = group is None
        if group is None:
            group = Group(name=name, description=description, source=source, external_id=external_id)
            self.db.add(group)
        group.name, group.description = name, description
        group.owner_id = owner_id
        group.external_data = external_data
        group.external_parent_id = parent_external_id
        await self.db.flush()
        await self._link_parents(source, group, parent_external_id)

        wanted = set(member_ids)
        current = set(
            await self.db.scalars(
                select(GroupMember.user_id).where(GroupMember.group_id == group.id, GroupMember.user_id.is_not(None))
            )
        )
        # Someone invited by email who has signed in since is a member by their subject: they stay as long as the
        # other system still has the email, not only while it has the subject.
        by_invitation = {
            user_id
            for user_id, origin in await self.db.execute(
                select(GroupMember.user_id, GroupMember.origin_identifier_hash).where(
                    GroupMember.group_id == group.id,
                    GroupMember.status == MemberStatus.ACTIVE,
                    GroupMember.origin_identifier_hash.is_not(None),
                )
            )
            if origin in (pending or {})
        }
        removed = current - wanted - by_invitation
        added = wanted - current
        if removed:
            await self.db.execute(
                delete(GroupMember).where(GroupMember.group_id == group.id, GroupMember.user_id.in_(removed))
            )
        self.db.add_all(GroupMember(group_id=group.id, user_id=user_id) for user_id in sorted(added))
        pending_count = await self._sync_pending(group.id, pending or {})
        await self.db.flush()
        return GroupSyncResult(group, created, len(added), len(removed), pending_count)

    async def _link_parents(self, source: ResourceSource, group: Group, parent_external_id: str | None) -> None:
        """Puts the group under the copy of its parent, if that one exists (and does not sit under the group), and
        the copies that were waiting for this group under it."""
        parent = await self._get_external(source, parent_external_id) if parent_external_id else None
        if parent is not None and group.id not in await self.ancestor_ids(parent.id):
            group.parent_id = parent.id
        else:
            group.parent_id = None
        await self.db.flush()
        await self.db.execute(
            update(Group)
            .where(
                Group.source == source,
                Group.external_parent_id == group.external_id,
                Group.id != group.id,
                Group.id.not_in(await self.ancestor_ids(group.id)),
            )
            .values(parent_id=group.id)
        )

    async def _sync_pending(self, group_id: uuid.UUID, wanted: dict[str, str]) -> int:
        """The invitations of the group are exactly `wanted`: the ones that are gone from the other system go too."""
        pending = set(
            await self.db.scalars(
                select(GroupMember.invited_identifier_hash).where(
                    GroupMember.group_id == group_id, GroupMember.status == MemberStatus.PENDING
                )
            )
        )
        # Whoever signed in since is a member already, by that invitation: there is no second one to make.
        accepted = set(
            await self.db.scalars(
                select(GroupMember.origin_identifier_hash).where(
                    GroupMember.group_id == group_id,
                    GroupMember.status == MemberStatus.ACTIVE,
                    GroupMember.origin_identifier_hash.is_not(None),
                )
            )
        )
        gone = pending - wanted.keys()
        if gone:
            await self.db.execute(
                delete(GroupMember).where(
                    GroupMember.group_id == group_id,
                    GroupMember.status == MemberStatus.PENDING,
                    GroupMember.invited_identifier_hash.in_(gone),
                )
            )
        self.db.add_all(
            GroupMember(
                group_id=group_id,
                status=MemberStatus.PENDING,
                invited_identifier_hash=hashed,
                origin_identifier_hash=hashed,
                display_hint=hint,
            )
            for hashed, hint in sorted(wanted.items())
            if hashed not in pending | accepted
        )
        return len(wanted)

    async def external_ids(self, source: ResourceSource) -> list[str]:
        result = await self.db.scalars(
            select(Group.external_id).where(
                Group.source == source, Group.external_id.is_not(None), Group.adopted_at.is_(None)
            )
        )
        return list(result)

    async def adopt(self, group: Group, owner_id: str | None = None) -> bool:
        """Takes a copied group over: managed here from now on, its members and the shares that point to it as they
        are. It keeps its owner if the other system gave it one, unless `owner_id` says who owns it. False if it was
        not a copy waiting to be taken."""
        if not group.is_copy:
            return False
        group.adopted_at = datetime.now(UTC)
        if owner_id is not None:
            group.owner_id = owner_id
        await self.db.flush()
        return True

    async def copies(self) -> list[Group]:
        """The groups copied from another system that Muffin has not taken over, by name."""
        return list(
            await self.db.scalars(
                select(Group)
                .where(Group.source != ResourceSource.MUFFIN, Group.adopted_at.is_(None))
                .order_by(Group.name)
            )
        )

    async def delete_external(self, source: ResourceSource, external_id: str) -> bool:
        group = await self._get_external(source, external_id)
        if group is None or group.adopted_at is not None:
            return False
        await self.db.delete(group)
        await self.db.flush()
        return True

    # -- the groups people manage here (#455) ---------------------------------------------------------------

    async def list_visible(self, user_id: str, is_admin: bool) -> list[tuple[Group, int, int]]:
        """(group, active members, pending invitations) of the groups the caller owns or is in - all of them for
        an administrator - by name."""
        active = (
            select(GroupMember.group_id, func.count().label("n"))
            .where(GroupMember.status == MemberStatus.ACTIVE)
            .group_by(GroupMember.group_id)
            .subquery()
        )
        pending = (
            select(GroupMember.group_id, func.count().label("n"))
            .where(GroupMember.status == MemberStatus.PENDING)
            .group_by(GroupMember.group_id)
            .subquery()
        )
        statement = (
            select(Group, func.coalesce(active.c.n, 0), func.coalesce(pending.c.n, 0))
            .outerjoin(active, active.c.group_id == Group.id)
            .outerjoin(pending, pending.c.group_id == Group.id)
            .order_by(func.lower(Group.name))
        )
        if not is_admin:
            member_of = select(GroupMember.group_id).where(
                GroupMember.user_id == user_id, GroupMember.status == MemberStatus.ACTIVE
            )
            statement = statement.where(or_(Group.owner_id == user_id, Group.id.in_(member_of)))
        return [
            (group, int(n_active), int(n_pending)) for group, n_active, n_pending in (await self.db.execute(statement))
        ]

    async def get(self, group_id: uuid.UUID) -> Group | None:
        return await self.db.get(Group, group_id)

    async def is_member(self, group_id: uuid.UUID, user_id: str) -> bool:
        return (
            await self.db.scalar(
                select(GroupMember.id).where(
                    GroupMember.group_id == group_id,
                    GroupMember.user_id == user_id,
                    GroupMember.status == MemberStatus.ACTIVE,
                )
            )
            is not None
        )

    async def create(self, owner_id: str, name: str, description: str, parent_id: uuid.UUID | None = None) -> Group:
        group = Group(name=name, description=description, owner_id=owner_id, parent_id=parent_id)
        self.db.add(group)
        await self.db.flush()
        return group

    async def delete(self, group: Group) -> None:
        """The group, its members, and the shares of collections that pointed to it (a share holds the group's id
        as a plain string: nothing else would remove it)."""
        await self.db.execute(
            delete(CollectionShare).where(
                CollectionShare.subject_type == ShareSubjectType.GROUP,
                CollectionShare.subject_id == str(group.id),
            )
        )
        await self.db.delete(group)
        await self.db.flush()

    async def list_members(self, group_id: uuid.UUID) -> list[tuple[GroupMember, str | None]]:
        """The members with the name their profile shows, if they ever signed in: active ones first."""
        statement = (
            select(GroupMember, UserProfile.display)
            .outerjoin(UserProfile, UserProfile.user_id == GroupMember.user_id)
            .where(GroupMember.group_id == group_id)
            .order_by(GroupMember.status, GroupMember.created_at)
        )
        return [(member, display) for member, display in (await self.db.execute(statement))]

    async def get_member(self, group_id: uuid.UUID, member_id: uuid.UUID) -> GroupMember | None:
        return await self.db.scalar(
            select(GroupMember).where(GroupMember.group_id == group_id, GroupMember.id == member_id)
        )

    async def add_member(
        self,
        group_id: uuid.UUID,
        *,
        user_id: str | None = None,
        identifier_hash: str | None = None,
        display_hint: str | None = None,
    ) -> GroupMember:
        member = GroupMember(
            group_id=group_id,
            user_id=user_id,
            status=MemberStatus.ACTIVE if user_id is not None else MemberStatus.PENDING,
            invited_identifier_hash=identifier_hash,
            display_hint=display_hint,
        )
        self.db.add(member)
        await self.db.flush()
        return member

    async def remove_member(self, member: GroupMember) -> None:
        await self.db.delete(member)
        await self.db.flush()

    async def resolve_pending_members(self, identifier_hash: str, user_id: str) -> None:
        """Turns the invitations made under this email into members now that the person signed in (passive, like
        the shares: nothing the inviter does can trigger or observe it). An invitation to a group they already
        are in by their subject is just dropped."""
        already_in = select(GroupMember.group_id).where(
            GroupMember.user_id == user_id, GroupMember.status == MemberStatus.ACTIVE
        )
        await self.db.execute(
            delete(GroupMember).where(
                GroupMember.status == MemberStatus.PENDING,
                GroupMember.invited_identifier_hash == identifier_hash,
                GroupMember.group_id.in_(already_in),
            )
        )
        await self.db.execute(
            update(GroupMember)
            .where(GroupMember.status == MemberStatus.PENDING, GroupMember.invited_identifier_hash == identifier_hash)
            .values(status=MemberStatus.ACTIVE, user_id=user_id, invited_identifier_hash=None, display_hint=None)
        )
