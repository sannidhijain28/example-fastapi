"""add content column to posts table

Revision ID: 8dea2878fb76
Revises: 9522716e1a38
Create Date: 2025-10-04 20:25:01.820240

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8dea2878fb76'
down_revision: Union[str, Sequence[str], None] = '9522716e1a38'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=True))
   


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")   
