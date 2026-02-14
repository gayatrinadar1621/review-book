"""Rename reviews table name

Revision ID: 0d4ceafdf9d3
Revises: 02b81281d875
Create Date: 2026-02-10 22:11:44.238868

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# ---- added by me ----- 
import sqlmodel
# ---- added by me ----- 



# revision identifiers, used by Alembic.
revision: str = '0d4ceafdf9d3'
down_revision: Union[str, Sequence[str], None] = '02b81281d875'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.rename_table('reviewsmodel', 'reviews')


def downgrade() -> None:
    """Downgrade schema."""
    pass
