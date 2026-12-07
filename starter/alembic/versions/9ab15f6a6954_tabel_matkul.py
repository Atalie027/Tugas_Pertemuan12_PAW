"""tabel matkul

Revision ID: 9ab15f6a6954
Revises: 
Create Date: 2026-12-07 12:25:37.287329

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9ab15f6a6954'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "matkul",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("kode", sa.String(length=12), nullable=False),
        sa.Column("nama", sa.Text(), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
        sa.UniqueConstraint("kode"),
        sa.CheckConstraint("sks BETWEEN 1 AND 6"),
    )


def downgrade() -> None:
    op.drop_table("matkul")
    # ### end Alembic commands ###
