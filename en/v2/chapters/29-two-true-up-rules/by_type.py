import pandas as pd

from experiment import credit_kwh, build_table
from trueup.calculation import RATE

table = build_table()
dollars = pd.DataFrame({
    "type": table["type"],
    "share": (credit_kwh(table, 0) * RATE).round(2),
    "usage": (credit_kwh(table, 1) * RATE).round(2)})
by_type = dollars.groupby("type")[["share", "usage"]].sum()
by_type["difference"] = by_type["usage"] - by_type["share"]
print((by_type / 1000).round(1).to_string())
