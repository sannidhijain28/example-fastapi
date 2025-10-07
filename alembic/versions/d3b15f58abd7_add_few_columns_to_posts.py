"""add few columns to posts

Revision ID: d3b15f58abd7
Revises: d65374397872
Create Date: 2025-10-05 11:22:21.119946

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd3b15f58abd7'
down_revision: Union[str, Sequence[str], None] = 'd65374397872'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',
    sa.Column('published', sa.Boolean(), nullable=False, server_default=sa.text('true')))


    
    op.add_column('posts',
    sa.Column('created_at',sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text('NOW()')),)
    pass


def downgrade() -> None:
    op.delete_column('posts','published')
    op.delete_column('posts','created_at')
    pass