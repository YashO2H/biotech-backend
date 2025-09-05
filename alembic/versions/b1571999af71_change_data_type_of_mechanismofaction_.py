"""change data type of mechanismOfAction to longText of web_scrapper table

Revision ID: b1571999af71
Revises: bfe1690a6dd5
Create Date: 2025-08-28 14:42:21.682877

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = 'b1571999af71'
down_revision: Union[str, Sequence[str], None] = 'bfe1690a6dd5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema: change mechanismOfAction to LONGTEXT utf8mb4"""
    op.alter_column(
        "web_scrapper",
        "mechanismOfAction",
        existing_type=sa.Text(),
        type_=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        existing_nullable=True
    )


def downgrade() -> None:
    """Downgrade schema: revert to TEXT utf8mb4"""
    op.alter_column(
        "web_scrapper",
        "mechanismOfAction",
        existing_type=mysql.LONGTEXT(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        type_=sa.Text(charset="utf8mb4", collation="utf8mb4_unicode_ci"),
        existing_nullable=True
    )