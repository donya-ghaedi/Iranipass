"""complete user roles

Revision ID: 9d81b3410a62
Revises: 06811e386e4d
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "9d81b3410a62"
down_revision: Union[str, Sequence[str], None] = "06811e386e4d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "users",
        "password_hash",
        existing_type=sa.String(length=255),
        nullable=True,
    )


def downgrade() -> None:
    op.alter_column(
        "users",
        "password_hash",
        existing_type=sa.String(length=255),
        nullable=False,
    )
