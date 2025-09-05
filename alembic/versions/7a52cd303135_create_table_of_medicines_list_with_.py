"""create table of medicines list with createdAt, updatedAt and deletedAt column

Revision ID: 7a52cd303135
Revises: 3e20ce206a26
Create Date: 2025-08-23 12:18:22.559718
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7a52cd303135'
down_revision: Union[str, Sequence[str], None] = '3e20ce206a26'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "medicines",
        sa.Column("id", sa.String(36), primary_key=True),  # UUID style
        sa.Column("name", sa.String(255), nullable=False),  # medicine name
        sa.Column("created_at", sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(), nullable=True),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("medicines")
