"""tambah kolom deskripsi

Revision ID: ba565e7e24b6
Revises: 9ab15f6a6954
Create Date: 2026-12-07 12:38:39.891012

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ba565e7e24b6'
down_revision: Union[str, Sequence[str], None] = '9ab15f6a6954'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("matkul", sa.Column("deskripsi", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")
    # ### end Alembic commands ###
