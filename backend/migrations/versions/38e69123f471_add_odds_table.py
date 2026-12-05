"""add odds table

Revision ID: 38e69123f471
Revises: b2b49539890f
Create Date: 2026-12-05 16:36:08.877220

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "38e69123f471"
down_revision: Union[str, Sequence[str], None] = "b2b49539890f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "odds",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("match_id", sa.Integer(), nullable=False),
        sa.Column("bookmaker_id", sa.Integer(), nullable=False),
        sa.Column("market", sa.String(), nullable=False),
        sa.Column("selection", sa.String(), nullable=False),
        sa.Column("odds", sa.Float(), nullable=False),
        sa.Column(
            "active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(
            ["match_id"],
            ["matches.id"],
        ),
        sa.ForeignKeyConstraint(
            ["bookmaker_id"],
            ["bookmakers.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        op.f("ix_odds_id"),
        "odds",
        ["id"],
        unique=False,
    )

    op.create_index(
        op.f("ix_odds_match_id"),
        "odds",
        ["match_id"],
        unique=False,
    )

    op.create_index(
        op.f("ix_odds_bookmaker_id"),
        "odds",
        ["bookmaker_id"],
        unique=False,
    )

    op.create_index(
        op.f("ix_odds_market"),
        "odds",
        ["market"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_odds_market"),
        table_name="odds",
    )

    op.drop_index(
        op.f("ix_odds_bookmaker_id"),
        table_name="odds",
    )

    op.drop_index(
        op.f("ix_odds_match_id"),
        table_name="odds",
    )

    op.drop_index(
        op.f("ix_odds_id"),
        table_name="odds",
    )

    op.drop_table("odds")