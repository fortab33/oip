"""add matches table

Revision ID: b2b49539890f
Revises: bac5c31e50a7
Create Date: 2026-12-05 15:56:11.182190

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "b2b49539890f"
down_revision: Union[str, Sequence[str], None] = "bac5c31e50a7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "matches",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("league_id", sa.Integer(), nullable=False),
        sa.Column("home_team", sa.String(), nullable=False),
        sa.Column("away_team", sa.String(), nullable=False),
        sa.Column("start_time", sa.DateTime(), nullable=False),
        sa.Column(
            "status",
            sa.String(),
            nullable=False,
            server_default="scheduled",
        ),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(
            ["league_id"],
            ["leagues.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        op.f("ix_matches_id"),
        "matches",
        ["id"],
        unique=False,
    )

    op.create_index(
        op.f("ix_matches_league_id"),
        "matches",
        ["league_id"],
        unique=False,
    )

    op.create_index(
        op.f("ix_matches_start_time"),
        "matches",
        ["start_time"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_matches_start_time"),
        table_name="matches",
    )

    op.drop_index(
        op.f("ix_matches_league_id"),
        table_name="matches",
    )

    op.drop_index(
        op.f("ix_matches_id"),
        table_name="matches",
    )

    op.drop_table("matches")