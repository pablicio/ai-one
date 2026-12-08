"""The training table, with the computed variables."""
import pandas as pd

from risk.target import portfolio, with_target

RATE = 0.045                          # interest per month
CUT = pd.Timestamp("2025-07-01")  # the date that splits
SEAL = pd.Timestamp("2025-12-01")  # the test: nobody looks


def with_features(t):
    """Adds the installment and the declared burden."""
    t = t.copy()
    n = t["installments"]
    t["payment"] = t["amount"] * RATE / (1 - (1 + RATE) ** -n)
    rev = t["declared_revenue"]
    t["burden"] = t["payment"] / rev
    return t


def table():
    """The mature loans, with target and variables."""
    return with_features(with_target(portfolio()))


def train_valid(t):
    """Split in time: the past trains, the recent validates."""
    before = t["origination_date"] < CUT
    return t[before], t[~before]


def seal(t):
    """Splits off the test months, which open only once."""
    before = t["origination_date"] < SEAL
    return t[before], t[~before]
