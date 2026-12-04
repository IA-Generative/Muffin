"""muffin groups only

Revision ID: a9d4f6b1c245
Revises: f8c3e5a0b134
Create Date: 2026-12-04 12:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "a9d4f6b1c245"
down_revision: str | Sequence[str] | None = "f8c3e5a0b134"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """The groups of the Keycloak token are no longer read: what was kept of them goes."""
    op.drop_column("api_keys", "owner_groups")
    op.drop_column("assistants", "a2a_owner_groups")
    # Shares waiting for someone in a Keycloak group to sign in can never be resolved now.
    op.execute("DELETE FROM collection_shares WHERE subject_type = 'GROUP' AND status = 'PENDING'")
    op.execute("DELETE FROM assistant_shares WHERE subject_type = 'GROUP' AND status = 'PENDING'")


def downgrade() -> None:
    """Downgrade schema."""
    op.add_column(
        "assistants",
        sa.Column("a2a_owner_groups", postgresql.JSONB(astext_type=sa.Text()), server_default="[]", nullable=False),
    )
    op.add_column(
        "api_keys",
        sa.Column("owner_groups", postgresql.JSONB(astext_type=sa.Text()), server_default="[]", nullable=False),
    )
