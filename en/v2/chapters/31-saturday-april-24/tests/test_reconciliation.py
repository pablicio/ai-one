"""Regression: February's reconciliation, to the cent."""
import pytest

from trueup.calculation import RATE
from trueup.reconciliation import reconcile


@pytest.fixture(scope="module")
def february():
    return reconcile("2027-02")


def test_credit_that_was_missing(february):
    assert round(february["missing"].sum(), 2) == 47_312.18


def test_the_twenty_cents(february):
    missing = february["missing"].sum()
    one_by_one = missing - february["missing_kwh"] * RATE
    leftover = february["leftover_kwh"] * RATE
    difference = missing - february["hq_dollars"]
    expected = pytest.approx(one_by_one - leftover, abs=0.005)
    assert difference == expected
