"""add content column to movie table

Revision ID: 74e6c0971010
Revises: 4dfddd140e8f
Create Date: 2026-07-24 15:13:09.835479

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '74e6c0971010'
down_revision: Union[str, Sequence[str], None] = '4dfddd140e8f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("movie",sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('movie','content')
    pass
