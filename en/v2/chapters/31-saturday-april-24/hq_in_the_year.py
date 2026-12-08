import pandas as pd

from trueup.reading import RAW
from trueup.reconciliation import HQ

total = 0.0
for month in pd.period_range("2026-03", "2027-01", freq="M"):
    file = RAW / f"ged/compensation/compensation_{month}.csv"
    ged = pd.read_csv(file, sep=";", encoding="latin-1",
                      decimal=",", thousands=".")
    amount = ged.loc[ged["Name"] == HQ, "Amount ($)"].iloc[0]
    total += amount
    print(f"{month}  $ {amount:5.2f}")
print(f"in the year: $ {total:.2f}")
