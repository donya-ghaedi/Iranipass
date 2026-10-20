"""add category hierarchy and order item service field values

Revision ID: c3b6f2d84a19
Revises: 9d81b3410a62
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "c3b6f2d84a19"
down_revision: Union[str, Sequence[str], None] = "9d81b3410a62"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("categories", sa.Column("parent_id", sa.Integer(), nullable=True))
    op.create_foreign_key("fk_categories_parent_id", "categories", "categories", ["parent_id"], ["id"])
    op.add_column("order_items", sa.Column("service_field_values", sa.JSON(), nullable=True))


def downgrade() -> None:
    op.drop_column("order_items", "service_field_values")
    op.drop_constraint("fk_categories_parent_id", "categories", type_="foreignkey")
    op.drop_column("categories", "parent_id")
