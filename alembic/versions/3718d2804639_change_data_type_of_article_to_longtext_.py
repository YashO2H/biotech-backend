"""change data type of article to longText utf8mb4 of  bioarxiv table and pubmed table

Revision ID: 3718d2804639
Revises: b1571999af71
Create Date: 2025-08-28 15:52:52.533830

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '3718d2804639'
down_revision: Union[str, Sequence[str], None] = 'b1571999af71'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "pubmed",
        "article",
        existing_type=mysql.LONGTEXT(),
        type_=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        existing_nullable=True,
    )

    op.alter_column(
        "bioarxiv",
        "abstract",
        existing_type=mysql.LONGTEXT(),
        type_=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        existing_nullable=True,
    )


def downgrade() -> None:
    op.alter_column(
        "pubmed",
        "article",
        existing_type=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        type_=mysql.LONGTEXT(),
        existing_nullable=True,
    )

    op.alter_column(
        "bioarxiv",
        "abstract",
        existing_type=mysql.LONGTEXT(),
        type_=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        existing_nullable=True,
    )
