"""The late ones with every column: 23 numbers each."""
import pandas as pd

from delinquencies import PROFILE, late_ones


def wide_table():
    t = late_ones()
    business = pd.get_dummies(t["business_type"], dtype=float)
    extras = pd.DataFrame({
        "sole_prop_plus": (t["product"] == "Sole Prop Plus").astype(float),
        "online": (t["channel"] == "online").astype(float)})
    X = pd.concat([t[PROFILE], business, extras], axis=1)
    return t, X
