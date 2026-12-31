"""Aligning Orders schema to the Pydantic model

Revision ID: 40cdde34ee5f
Revises: 2abed879d1ef
Create Date: 2026-12-31 15:13:20.965407

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '40cdde34ee5f'
down_revision: Union[str, Sequence[str], None] = '2abed879d1ef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("orders", sa.Column("order_id", sa.Integer(), nullable=True))
    op.execute("UPDATE orders SET order_id = id")

    with op.batch_alter_table("orders", recreate="always") as batch_op:
        batch_op.alter_column("order_id", existing_type=sa.Integer(), nullable=False)
        batch_op.drop_column("id")
        batch_op.create_primary_key("pk_orders", ["order_id"])


def downgrade() -> None:
    op.add_column("orders", sa.Column("id", sa.Integer(), nullable=True))
    op.execute("UPDATE orders SET id = order_id")

    with op.batch_alter_table("orders", recreate="always") as batch_op:
        batch_op.alter_column("id", existing_type=sa.Integer(), nullable=False)
        batch_op.drop_column("order_id")
        batch_op.create_primary_key("pk_orders", ["id"])
