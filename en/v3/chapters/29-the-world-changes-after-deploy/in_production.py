"""The model from the file and the applications it received."""
import pandas as pd
import skops.io as sio

from risk.champion import FINAL_COLUMNS
from risk.data import with_features, seal, table
from risk.purpose import with_debt

FILE = "models/champion-1.0.0.skops"


def model():
    types = sio.get_untrusted_types(file=FILE)
    return sio.load(FILE, trusted=types)


def reference():
    """What the model saw in training: everything outside the seal."""
    unlocked, _ = seal(with_debt(table()))
    return unlocked


def applications():
    """The applications from 3/15 to 6/11, with collections of 6/14."""
    p = pd.read_csv("data/raw/production_applications.csv",
                    parse_dates=["origination_date"])
    col = pd.read_csv("data/raw/production_collections.csv")
    p = with_debt(with_features(p))
    return p.merge(col, on="application_id")


def scores(m, t):
    return m.predict_proba(t[FINAL_COLUMNS])[:, 1]
