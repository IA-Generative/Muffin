from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security.factory import RequestContext, get_current_user
from app.db import get_db
from app.repositories.role_repository import RoleRepository
from app.schemas.role import RoleUpdate, UserRoleOut

router = APIRouter(prefix="/roles", tags=["Roles"])

UserDep = Annotated[RequestContext, Depends(get_current_user)]
DbDep = Annotated[AsyncSession, Depends(get_db)]


def _admin_only(user: RequestContext) -> None:
    if not user.is_admin:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Only an administrator can do this")


@router.get("/users", summary="The people Muffin knows and their role (administrators only)")
async def list_users(user: UserDep, db: DbDep) -> list[UserRoleOut]:
    _admin_only(user)
    return [
        UserRoleOut(user_id=user_id, display=display, email=email, role=role)
        for user_id, display, email, role in await RoleRepository(db).list_users()
    ]


@router.put("/users/{user_id}", summary="Give a person a role (administrators only)", status_code=204)
async def set_role(user_id: str, data: RoleUpdate, user: UserDep, db: DbDep) -> None:
    _admin_only(user)
    if user_id == user.user_id:
        raise HTTPException(status.HTTP_409_CONFLICT, "You cannot change your own role")
    await RoleRepository(db).set_role(user_id, data.role, granted_by=user.user_id)
