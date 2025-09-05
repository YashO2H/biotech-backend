"""add onDelete cascade to the primary key table

Revision ID: 3e20ce206a26
Revises: 9380816a82c3
Create Date: 2025-08-23 11:55:46.850134

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '3e20ce206a26'
down_revision: Union[str, Sequence[str], None] = '9380816a82c3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # Drop existing FKs first before altering
    op.drop_constraint('bioarxiv_ibfk_1', 'bioarxiv', type_='foreignkey')
    op.drop_constraint('clinical_trial_ibfk_1', 'clinical_trial', type_='foreignkey')
    op.drop_constraint('pubmed_ibfk_1', 'pubmed', type_='foreignkey')

    # Recreate FKs with ON DELETE CASCADE
    op.create_foreign_key(
        None, 'bioarxiv', 'web_scrapper',
        ['web_scrapper_id'], ['id'],
        ondelete='CASCADE'
    )

    op.create_foreign_key(
        None, 'clinical_trial', 'web_scrapper',
        ['web_scrapper_id'], ['id'],
        ondelete='CASCADE'
    )

    op.create_foreign_key(
        None, 'pubmed', 'web_scrapper',
        ['web_scrapper_id'], ['id'],
        ondelete='CASCADE'
    )


def downgrade() -> None:
    """Downgrade schema."""

    # Drop new CASCADE FKs
    op.drop_constraint(None, 'bioarxiv', type_='foreignkey')
    op.drop_constraint(None, 'clinical_trial', type_='foreignkey')
    op.drop_constraint(None, 'pubmed', type_='foreignkey')

    # Restore original FK constraints without cascade
    op.create_foreign_key(
        'bioarxiv_ibfk_1', 'bioarxiv', 'web_scrapper',
        ['web_scrapper_id'], ['id']
    )

    op.create_foreign_key(
        'clinical_trial_ibfk_1', 'clinical_trial', 'web_scrapper',
        ['web_scrapper_id'], ['id']
    )

    op.create_foreign_key(
        'pubmed_ibfk_1', 'pubmed', 'web_scrapper',
        ['web_scrapper_id'], ['id']
    )
