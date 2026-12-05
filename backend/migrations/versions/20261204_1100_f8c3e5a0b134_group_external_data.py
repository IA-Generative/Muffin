"""group external data

Revision ID: f8c3e5a0b134
Revises: e7b2d4f9a023
Create Date: 2026-12-04 11:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "f8c3e5a0b134"
down_revision: str | Sequence[str] | None = "e7b2d4f9a023"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("groups", sa.Column("external_data", postgresql.JSONB(astext_type=sa.Text()), nullable=True))
    op.add_column("groups", sa.Column("external_parent_id", sa.String(), nullable=True))
    op.create_index(op.f("ix_groups_external_parent_id"), "groups", ["external_parent_id"], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_groups_external_parent_id"), table_name="groups")
    op.drop_column("groups", "external_parent_id")
    op.drop_column("groups", "external_data")
