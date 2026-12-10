"""Charges au forfait ou en provision sur le bail (libellé des quittances, LOC-07)

Révision : 0024
Précédente : 0023
Créée le : 2026-12-10 21:00:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0024"
down_revision: str | None = "0023"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("lease") as batch:
        batch.add_column(
            sa.Column("charges_flat", sa.Boolean(), nullable=False, server_default="0")
        )


def downgrade() -> None:
    with op.batch_alter_table("lease") as batch:
        batch.drop_column("charges_flat")
