"""add user table

Revision ID: 067c3ce907cb
Revises: 74e6c0971010
Create Date: 2026-07-24 15:38:34.062686

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '067c3ce907cb'
down_revision: Union[str, Sequence[str], None] = '74e6c0971010'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('user'
                    ,sa.Column('id',sa.Integer(),nullable=False),
                     sa.Column('email',sa.String(),nullable=False),
                     sa.Column('password',sa.String(),nullable=False),
                     sa.Column('createed_at',sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'),nullable=False),
                     sa.PrimaryKeyConstraint('id'),
                     sa.UniqueConstraint('email'))
    pass


def downgrade() -> None:
    op.drop_table('user')
    pass
