"""create biotech companies table

Revision ID: ccfa4777efc5
Revises: 6996f9a25b3c
Create Date: 2025-08-28 12:31:24.263381

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = 'ccfa4777efc5'
down_revision: Union[str, Sequence[str], None] = '6996f9a25b3c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "biotech_companies",
        sa.Column("id", sa.String(36), primary_key=True),  # UUID style
        sa.Column("name", sa.String(255), nullable=False),  # medicine name
        sa.Column("created_at", sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(), nullable=True),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("medicines")
