from pydantic import BaseModel

from app.models.role import RoleName


class UserRoleOut(BaseModel):
    user_id: str
    display: str | None
    email: str | None
    role: RoleName


class RoleUpdate(BaseModel):
    role: RoleName
