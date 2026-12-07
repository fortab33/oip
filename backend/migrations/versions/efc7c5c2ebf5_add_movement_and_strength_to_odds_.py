from alembic import op
import sqlalchemy as sa


revision = "efc7c5c2ebf5"
down_revision = "be4f40ba224b"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "odds_history",
        sa.Column(
            "movement",
            sa.String(),
            nullable=True,
        ),
    )

    op.add_column(
        "odds_history",
        sa.Column(
            "strength",
            sa.String(),
            nullable=True,
        ),
    )

    op.add_column(
        "odds_history",
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=True,
        ),
    )


def downgrade():
    op.drop_column(
        "odds_history",
        "created_at",
    )

    op.drop_column(
        "odds_history",
        "strength",
    )

    op.drop_column(
        "odds_history",
        "movement",
    )