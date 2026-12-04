"""group parent

Revision ID: e7b2d4f9a023
Revises: d6a1c3e8f912
Create Date: 2026-12-04 10:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "e7b2d4f9a023"
down_revision: str | Sequence[str] | None = "d6a1c3e8f912"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("groups", sa.Column("parent_id", sa.UUID(), nullable=True))
    op.create_index(op.f("ix_groups_parent_id"), "groups", ["parent_id"], unique=False)
    op.create_foreign_key("fk_groups_parent_id", "groups", "groups", ["parent_id"], ["id"], ondelete="SET NULL")


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("fk_groups_parent_id", "groups", type_="foreignkey")
    op.drop_index(op.f("ix_groups_parent_id"), table_name="groups")
    op.drop_column("groups", "parent_id")
