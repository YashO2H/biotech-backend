"""add password column in user table

Revision ID: 6dc4853a149c
Revises: f9c87665d379
Create Date: 2025-08-30 10:38:52.171535

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '6dc4853a149c'
down_revision: Union[str, Sequence[str], None] = 'f9c87665d379'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("user", sa.Column("password", sa.String(length=255), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("user", "password")
   
