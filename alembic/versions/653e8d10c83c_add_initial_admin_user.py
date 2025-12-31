"""add initial admin user

Revision ID: 653e8d10c83c
Revises: d3a2684ffbdc
Create Date: 2025-12-30 16:53:36.586294

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import String, Integer


# revision identifiers, used by Alembic.
revision: str = '653e8d10c83c'
down_revision: Union[str, Sequence[str], None] = 'd3a2684ffbdc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    users_table = table(
        'users',
        column('id', Integer),
        column('email', String),
        column('hashed_password', String),
    )

    # Usa un hash precalculado de "admin123"
    op.bulk_insert(
        users_table,
        [
            {
                "id": 1,
                "email": "admin@example.com",
                "hashed_password": "$2b$12$uQkZzFhQ7YwQ0Q8uQkZzFhQ7YwQ0Q8uQkZzFhQ7YwQ0Q8u"  # <-- reemplaza con tu hash real
            }
        ]
    )

def downgrade() -> None:
    op.execute("DELETE FROM users WHERE email='admin@example.com'")
