"""external data of copied collections and documents

Revision ID: b1e5a7c3d456
Revises: a9d4f6b1c245
Create Date: 2026-12-05 10:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "b1e5a7c3d456"
down_revision: str | Sequence[str] | None = "a9d4f6b1c245"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_TABLES = ("collections", "documents")


def upgrade() -> None:
    """Upgrade schema."""
    for table in _TABLES:
        op.add_column(table, sa.Column("external_data", postgresql.JSONB(astext_type=sa.Text()), nullable=True))
        op.add_column(table, sa.Column("external_created_at", sa.DateTime(timezone=True), nullable=True))
        op.add_column(table, sa.Column("external_updated_at", sa.DateTime(timezone=True), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    for table in _TABLES:
        op.drop_column(table, "external_updated_at")
        op.drop_column(table, "external_created_at")
        op.drop_column(table, "external_data")
