"""add created_at, updated_at, deleted_at in user table

Revision ID: f9c87665d379
Revises: 4d79532c802f
Create Date: 2025-08-29 16:40:43.928376

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f9c87665d379'
down_revision: Union[str, Sequence[str], None] = '4d79532c802f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("user", sa.Column("created_at", sa.DateTime(), server_default=sa.func.now(), nullable=False))
    op.add_column("user", sa.Column("updated_at", sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False))
    op.add_column("user", sa.Column("deleted_at", sa.DateTime(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("user", "deleted_at")
    op.drop_column("user", "updated_at")
    op.drop_column("user", "created_at")
