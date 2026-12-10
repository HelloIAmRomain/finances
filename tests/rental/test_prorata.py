"""Mois d'entrée et de sortie au prorata des jours occupés (bail meublé qui commence le 21)."""

from datetime import date

from hypothesis import given
from hypothesis import strategies as st

from app.rental.prorata import due_amounts, occupied


def test_entry_on_the_21st_of_september_is_ten_thirtieths() -> None:
    # 640 € + 60 € de provision, du 21 au 30 septembre : 233,33 €, dont 20 € de charges.
    assert due_amounts(64_000, 6_000, "2026-09", date(2026, 9, 21), None) == (23_333, 2_000)
    assert occupied("2026-09", date(2026, 9, 21), None) == (date(2026, 9, 21), date(2026, 9, 30))


def test_full_months_exit_month_and_short_stay() -> None:
    start = date(2026, 9, 21)
    assert due_amounts(64_000, 6_000, "2026-10", start, None) == (70_000, 6_000)
    assert due_amounts(64_000, 6_000, "2027-02", start, date(2027, 2, 14)) == (35_000, 3_000)
    assert due_amounts(31_000, 0, "2026-10", date(2026, 10, 10), date(2026, 10, 19)) == (10_000, 0)
    assert occupied("2027-02", start, date(2027, 2, 14)) == (date(2027, 2, 1), date(2027, 2, 14))


@given(st.integers(1, 500_000), st.integers(0, 100_000), st.integers(1, 28), st.integers(1, 28))
def test_prorata_never_exceeds_the_month_and_charges_stay_within(
    rent: int, charges: int, first: int, last: int
) -> None:
    start, end = sorted((date(2027, 2, first), date(2027, 2, last)))
    total, part = due_amounts(rent, charges, "2027-02", start, end)
    assert 0 <= total <= rent + charges and 0 <= part <= charges and part <= total
