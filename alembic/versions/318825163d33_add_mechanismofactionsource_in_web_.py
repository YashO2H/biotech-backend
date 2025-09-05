"""add mechanismOfActionSource in web_scrapper table

Revision ID: 318825163d33
Revises: 9739e2dba4ff
Create Date: 2025-09-01 18:08:14.607564

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '318825163d33'
down_revision: Union[str, Sequence[str], None] = '9739e2dba4ff'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("web_scrapper", sa.Column("mechanismOfActionSource", sa.String(255), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("web_scrapper", "mechanismOfActionSource")
