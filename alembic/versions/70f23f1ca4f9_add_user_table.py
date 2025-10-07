"""add user table

Revision ID: 70f23f1ca4f9
Revises: 8dea2878fb76
Create Date: 2025-10-04 22:58:59.372372

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '70f23f1ca4f9'
down_revision: Union[str, Sequence[str], None] = '8dea2878fb76'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False, primary_key=True),
        sa.Column('email', sa.String(), nullable=False, unique=True),
        sa.Column('password', sa.String(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True),
                  server_default=sa.text('now()'), nullable=False)
    )


def downgrade() -> None:
    op.drop_table('users')

  