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
    # These are the only roles accepted by the application. The conditional
    # inserts make the migration safe for databases that were seeded manually.
    op.execute(
        "IF NOT EXISTS (SELECT 1 FROM roles WHERE role_name = N'User') "
        "INSERT INTO roles (role_name, is_active) VALUES (N'User', 1)"
    )
    op.execute(
        "IF NOT EXISTS (SELECT 1 FROM roles WHERE role_name = N'Admin') "
        "INSERT INTO roles (role_name, is_active) VALUES (N'Admin', 1)"
    )


def downgrade() -> None:
    op.alter_column(
        "users",
        "password_hash",
        existing_type=sa.String(length=255),
        nullable=False,
    )
