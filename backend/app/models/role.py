import enum

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class RoleName(enum.StrEnum):
    """What a person may do here. Two roles: an administrator manages the platform, a user does not."""

    ADMIN = "admin"
    USER = "user"


class Role(Base):
    """The roles that exist - a fixed reference, seeded by the migration that creates it."""

    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(String(32), primary_key=True)
    description: Mapped[str] = mapped_column(Text, nullable=False, default="")


class UserRole(Base):
    """The role of a Keycloak subject. Nobody in this table is a user: the absence of a row means `user`.

    The Keycloak `admin` role keeps making an administrator on its own, whatever this table says: the role here
    adds administrators, it never takes the Keycloak one away."""

    __tablename__ = "user_roles"

    user_id: Mapped[str] = mapped_column(String, primary_key=True)
    role: Mapped[str] = mapped_column(ForeignKey("roles.name"), nullable=False, index=True)
    # Keycloak subject of the administrator who gave it, None for the ones the migration or a script gave.
    granted_by: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at = mapped_column(DateTime(timezone=True), server_default=func.now())
