"""add foreign-key to movie table

Revision ID: 82e7c40b3877
Revises: 067c3ce907cb
Create Date: 2026-07-24 16:08:46.823345

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '82e7c40b3877'
down_revision: Union[str, Sequence[str], None] = '067c3ce907cb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('movie',sa.Column('owner_id',sa.Integer(),nullable=False))
    op.create_foreign_key('movie_user_fk',source_table='movie',referent_table='user',local_cols=['owner_id'],remote_cols=['id'],ondelete="CASCADE")
    pass


def downgrade() -> None:
    op.drop_constraint('movie_user_fk',table_name='movie')
    op.drop_column('id','owner_id')
    pass
