import pandas as pd
import pytest

from trueup.reading import RAW
from trueup.reconciliation import HQ

MONTHS = [str(m) for m in pd.period_range("2026-03", "2027-02",
                                         freq="M")]


@pytest.mark.parametrize("month", MONTHS)
def test_hq_only_gets_rounding(month):
    file = RAW / f"ged/compensation/compensation_{month}.csv"
    ged = pd.read_csv(file, sep=";", encoding="latin-1",
                      decimal=",", thousands=".")
    amount = ged.loc[ged["Name"] == HQ, "Amount ($)"].iloc[0]
    assert abs(amount) <= 1.00
