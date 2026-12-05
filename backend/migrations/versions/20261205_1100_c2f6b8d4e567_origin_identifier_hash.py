"""the email a synchronised share or member was made for

Revision ID: c2f6b8d4e567
Revises: b1e5a7c3d456
Create Date: 2026-12-05 11:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "c2f6b8d4e567"
down_revision: str | Sequence[str] | None = "b1e5a7c3d456"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_TABLES = ("collection_shares", "group_members")


def upgrade() -> None:
    """Upgrade schema."""
    for table in _TABLES:
        op.add_column(table, sa.Column("origin_identifier_hash", sa.String(), nullable=True))
        op.create_index(op.f(f"ix_{table}_origin_identifier_hash"), table, ["origin_identifier_hash"], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    for table in _TABLES:
        op.drop_index(op.f(f"ix_{table}_origin_identifier_hash"), table_name=table)
        op.drop_column(table, "origin_identifier_hash")
