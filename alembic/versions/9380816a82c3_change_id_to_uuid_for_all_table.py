"""change id to uuid for all tables (MySQL-safe)

Revision ID: 9380816a82c3
Revises: edad26e2543d
Create Date: 2025-08-22 13:04:51.860805
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '9380816a82c3'
down_revision: Union[str, Sequence[str], None] = 'edad26e2543d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    conn = op.get_bind()

    # ---------------------
    # Step 1: Drop FKs
    # ---------------------
    op.drop_constraint("pubmed_ibfk_1", "pubmed", type_="foreignkey")
    op.drop_constraint("clinical_trial_ibfk_1", "clinical_trial", type_="foreignkey")
    op.drop_constraint("bioarxiv_ibfk_1", "bioarxiv", type_="foreignkey")

    # ---------------------
    # Step 2: Change id columns to CHAR(36)
    # ---------------------
    op.alter_column("web_scrapper", "id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )
    op.alter_column("pubmed", "id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )
    op.alter_column("clinical_trial", "id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )
    op.alter_column("bioarxiv", "id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )

    # ---------------------
    # Step 3: Change foreign keys to UUID
    # ---------------------
    op.alter_column("pubmed", "web_scrapper_id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )
    op.alter_column("clinical_trial", "web_scrapper_id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )
    op.alter_column("bioarxiv", "web_scrapper_id",
        existing_type=sa.Integer(),
        type_=sa.String(36),
        existing_nullable=False
    )

    # ---------------------
    # Step 4: Recreate FKs with ON DELETE CASCADE
    # ---------------------
    op.create_foreign_key(
        "pubmed_ibfk_1", "pubmed", "web_scrapper",
        ["web_scrapper_id"], ["id"], ondelete="CASCADE"
    )
    op.create_foreign_key(
        "clinical_trial_ibfk_1", "clinical_trial", "web_scrapper",
        ["web_scrapper_id"], ["id"], ondelete="CASCADE"
    )
    op.create_foreign_key(
        "bioarxiv_ibfk_1", "bioarxiv", "web_scrapper",
        ["web_scrapper_id"], ["id"], ondelete="CASCADE"
    )


def downgrade():
    # Drop UUID foreign keys
    op.drop_constraint("pubmed_ibfk_1", "pubmed", type_="foreignkey")
    op.drop_constraint("clinical_trial_ibfk_1", "clinical_trial", type_="foreignkey")
    op.drop_constraint("bioarxiv_ibfk_1", "bioarxiv", type_="foreignkey")

    # Change back to INT
    op.alter_column("web_scrapper", "id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )
    op.alter_column("pubmed", "id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )
    op.alter_column("clinical_trial", "id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )
    op.alter_column("bioarxiv", "id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )

    op.alter_column("pubmed", "web_scrapper_id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )
    op.alter_column("clinical_trial", "web_scrapper_id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )
    op.alter_column("bioarxiv", "web_scrapper_id",
        existing_type=sa.String(36),
        type_=sa.Integer(),
        existing_nullable=False
    )

    # Recreate INT foreign keys (no cascade, like original)
    op.create_foreign_key(
        "pubmed_ibfk_1", "pubmed", "web_scrapper",
        ["web_scrapper_id"], ["id"]
    )
    op.create_foreign_key(
        "clinical_trial_ibfk_1", "clinical_trial", "web_scrapper",
        ["web_scrapper_id"], ["id"]
    )
    op.create_foreign_key(
        "bioarxiv_ibfk_1", "bioarxiv", "web_scrapper",
        ["web_scrapper_id"], ["id"]
    )
