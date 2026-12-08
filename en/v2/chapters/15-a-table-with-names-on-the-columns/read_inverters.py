import json
from pathlib import Path

import pandas as pd

raw = Path("data/raw/inverters")


def read_a(month):
    """Manufacturer A: Latin-1, ';', a title row."""
    path = raw / "espanola" / f"espanola_{month}.csv"
    return pd.read_csv(path, sep=";", skiprows=1,
                       encoding="latin-1", decimal=",",
                       thousands=".")


def read_b(days):
    """Manufacturer B: one JSON from the API per day."""
    parts = []
    for day in days:
        path = raw / "pojoaque" / f"{day}.json"
        body = json.loads(path.read_text(encoding="utf-8"))
        parts.append(pd.DataFrame(body["readings"]))
    return pd.concat(parts, ignore_index=True)


def read_c(month):
    """Manufacturer C: UTF-8 with BOM, comma between fields."""
    folder = raw / "tesuque"
    return pd.read_csv(folder / f"tesuque_{month}.csv",
                       encoding="utf-8-sig")


a = read_a("2027-02")
b = read_b(pd.date_range("2027-02-01", "2027-02-28").date)
c = read_c("2027-02")
for name, table in [("A", a), ("B", b), ("C", c)]:
    types = [str(t) for t in table.dtypes]
    print(name, table.shape, types)

print("February generation, in kWh:")
print(f"  Española   {a['Energy'].sum() / 1000:11,.2f}")
positives = b["energy_kwh"].clip(lower=0)
print(f"  Pojoaque   {positives.sum():11,.2f}")
print(f"  Tesuque    {c['energy_kwh'].sum():11,.2f}")
