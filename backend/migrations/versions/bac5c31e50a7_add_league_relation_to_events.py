"""add league relation to events

Revision ID: bac5c31e50a7
Revises: 1a9ddcbb8252
Create Date: 2026-12-05 14:06:59.181543

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bac5c31e50a7'
down_revision: Union[str, Sequence[str], None] = '1a9ddcbb8252'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('events') as batch_op:
        batch_op.create_foreign_key(
            'fk_events_league_id',
            'leagues',
            ['league_id'],
            ['id'],
        )


def downgrade() -> None:
    """Downgrade schema."""

    with op.batch_alter_table('events') as batch_op:
        batch_op.drop_constraint(
            'fk_events_league_id',
            type_='foreignkey',
        )
