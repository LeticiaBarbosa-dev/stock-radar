"""ativa rls em stocks

Revision ID: cdbf9ce16adc
Revises: 7a53172f873d
Create Date: 2026-12-21 21:17:57.132013

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cdbf9ce16adc'
down_revision: Union[str, Sequence[str], None] = '7a53172f873d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("ALTER TABLE stocks ENABLE ROW LEVEL SECURITY")


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("ALTER TABLE stocks DISABLE ROW LEVEL SECURITY")