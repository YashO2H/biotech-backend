"""create table user

Revision ID: 4d79532c802f
Revises: eaf2105c9002
Create Date: 2025-08-29 13:05:53.978515

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4d79532c802f'
down_revision: Union[str, Sequence[str], None] = 'eaf2105c9002'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'user',
        sa.Column('id', sa.String(36), primary_key=True, nullable=False),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('firstName', sa.String(100), nullable=True),
        sa.Column('lastName', sa.String(100), nullable=True),
        sa.Column('organization', sa.String(255), nullable=True),
        sa.Column('role', sa.String(50), nullable=True),
    )

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('user')

