"""change data type of official_trail to Text utf8mb4 of clinical_trail table

Revision ID: eaf2105c9002
Revises: 3718d2804639
Create Date: 2025-08-28 16:15:01.456116

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = 'eaf2105c9002'
down_revision: Union[str, Sequence[str], None] = '3718d2804639'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Just modify the column
    op.execute(
        "ALTER TABLE clinical_trial "
        "MODIFY official_title LONGTEXT "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
    )

def downgrade():
    # Revert back to TEXT with utf8 if needed
    op.execute(
        "ALTER TABLE clinical_trial "
        "MODIFY official_title TEXT "
        "CHARACTER SET utf8 COLLATE utf8_general_ci;"
    )