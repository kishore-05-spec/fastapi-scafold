"""user model

Revision ID: 3f99269b1b09
Revises: 082d89498fdc
Create Date: 2025-10-20 16:15:26.966504

"""

from collections.abc import Sequence

import sqlalchemy as sa
import sqlmodel.sql.sqltypes
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "3f99269b1b09"
down_revision: str | None = "082d89498fdc"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "user",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("email", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column(
            "role",
            postgresql.ENUM("ADMIN", "USER", name="enum_app_user_role", schema="app"),
            server_default=sa.text("'USER'"),
            nullable=False,
        ),
        sa.Column("ic_id", sa.Integer(), nullable=False),
        sa.Column("bu_id", sa.Integer(), nullable=False),
        sa.Column(
            "created_at",
            postgresql.TIMESTAMP(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "modified_at",
            postgresql.TIMESTAMP(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["bu_id"], ["app.business_unit.id"]),
        sa.ForeignKeyConstraint(["ic_id"], ["app.independent_company.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
        schema="app",
    )


def downgrade() -> None:
    """Downgrade schema."""
    raise RuntimeError("We do not allow downgrades")
