"""add odds history analytics fields

Revision ID: 39deba70615f
Revises: efc7c5c2ebf5
Create Date: 2026-12-06 15:58:47.266995
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "39deba70615f"
down_revision: Union[str, Sequence[str], None] = "efc7c5c2ebf5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column(
        "odds_history",
        sa.Column(
            "velocity",
            sa.String(length=32),
            nullable=False,
            server_default="UNKNOWN",
        ),
    )

    op.add_column(
        "odds_history",
        sa.Column(
            "bookmaker_weight",
            sa.Integer(),
            nullable=False,
            server_default="40",
        ),
    )

    op.add_column(
        "odds_history",
        sa.Column(
            "sharp_score",
            sa.Integer(),
            nullable=False,
            server_default="0",
        ),
    )


def downgrade() -> None:

    op.drop_column(
        "odds_history",
        "sharp_score",
    )

    op.drop_column(
        "odds_history",
        "bookmaker_weight",
    )

    op.drop_column(
        "odds_history",
        "velocity",
    )