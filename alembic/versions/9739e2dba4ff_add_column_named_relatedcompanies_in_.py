"""add column named relatedCompanies in web_scrapper table

Revision ID: 9739e2dba4ff
Revises: 6dc4853a149c
Create Date: 2025-08-30 12:45:50.677167

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql
from sqlalchemy.dialects.mysql import JSON

# revision identifiers, used by Alembic.
revision: str = '9739e2dba4ff'
down_revision: Union[str, Sequence[str], None] = '6dc4853a149c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("web_scrapper", sa.Column("relatedCompanies", JSON, nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("web_scrapper", "relatedCompanies")
    
