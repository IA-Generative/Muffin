from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.role import RoleName, UserRole
from app.models.token_usage import UserProfile


class RoleRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def is_admin(self, user_id: str) -> bool:
        role = await self.db.scalar(select(UserRole.role).where(UserRole.user_id == user_id))
        return role == RoleName.ADMIN

    async def list_users(self) -> list[tuple[str, str | None, str | None, str]]:
        """Everyone Muffin knows (they opened the application once) or gave a role: (id, name, email, role)."""
        known = {
            row.user_id: (row.display, row.email)
            for row in await self.db.execute(select(UserProfile.user_id, UserProfile.display, UserProfile.email))
        }
        roles = dict((await self.db.execute(select(UserRole.user_id, UserRole.role))).all())
        return sorted(
            (
                (user_id, *known.get(user_id, (None, None)), roles.get(user_id, RoleName.USER))
                for user_id in known.keys() | roles.keys()
            ),
            key=lambda row: ((row[1] or "").lower(), row[0]),
        )

    async def set_role(self, user_id: str, role: RoleName, granted_by: str | None) -> None:
        """A user is the absence of a row: giving that role removes it."""
        if role == RoleName.USER:
            await self.db.execute(delete(UserRole).where(UserRole.user_id == user_id))
        else:
            statement = insert(UserRole).values(user_id=user_id, role=role, granted_by=granted_by)
            await self.db.execute(
                statement.on_conflict_do_update(
                    index_elements=[UserRole.user_id], set_={"role": role, "granted_by": granted_by}
                )
            )
        await self.db.commit()
