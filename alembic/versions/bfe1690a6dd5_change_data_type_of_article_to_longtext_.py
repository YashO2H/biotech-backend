"""change data type of article to longText of  bioarxiv table and pubmed table

Revision ID: bfe1690a6dd5
Revises: ccfa4777efc5
Create Date: 2025-08-28 13:13:07.263119

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = 'bfe1690a6dd5'
down_revision: Union[str, Sequence[str], None] = 'ccfa4777efc5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column(
        "pubmed",
        "article",
        existing_type=sa.Text(),
        type_=mysql.LONGTEXT,
        existing_nullable=True
    )

    op.alter_column(
        "bioarxiv",
        "abstract",
        existing_type=sa.Text(),
        type_=mysql.LONGTEXT,
        existing_nullable=True
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column(
        "pubmed",
        "article",
        existing_type=mysql.LONGTEXT,
        type_=sa.Text(),
        existing_nullable=True
    )
   
    op.alter_column(
        "bioarxiv",
        "abstract",
        existing_type=mysql.LONGTEXT,
        type_=sa.Text(),
        existing_nullable=True
    )
