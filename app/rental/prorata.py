"""Mois partiels d'un bail (entrée ou sortie en cours de mois) : montant dû au prorata des jours
occupés sur les jours du mois civil, arrondi au centime (233,33 € pour 700 € du 21 au 30 septembre).
Fonctions pures."""

from datetime import date
from fractions import Fraction

from app.money import round_to_cents
from app.months import month_end, month_start


def occupied(period: str, start: date, end: date | None) -> tuple[date, date]:
    """Premier et dernier jour du mois `period` couverts par le bail."""
    last = month_end(period)
    return max(month_start(period), start), min(last, end) if end else last


def due_amounts(
    rent_cents: int, charges_cents: int, period: str, start: date, end: date | None
) -> tuple[int, int]:
    """Montant dû (charges comprises) et part des charges pour le mois `period`."""
    first, last = occupied(period, start, end)
    days, month_days = (last - first).days + 1, month_end(period).day
    if days >= month_days:
        return rent_cents + charges_cents, charges_cents
    share = Fraction(max(days, 0), month_days)
    return round_to_cents((rent_cents + charges_cents) * share), round_to_cents(
        charges_cents * share
    )
