from pathlib import Path

import pandas as pd

from trueup.cleaning import normalized_id

folder = Path("data/raw/ged/usage")
months = pd.period_range("2026-03", "2027-02", freq="M")
parts = [pd.read_csv(folder / f"usage_{month}.csv",
                      dtype={"member_id": "string"})
          for month in months]
usage = pd.concat(parts, ignore_index=True)
usage["member_id"] = normalized_id(usage["member_id"])
yearly = usage.groupby("member_id")["kwh"].sum().round(2)
print(f"{len(usage):,} rows, {len(yearly):,} members")
print(f"Mr. Dirceu: {yearly['06041976598']:,.2f} kWh in the year")
Path("data/processed").mkdir(exist_ok=True)
yearly.to_csv("data/processed/yearly_usage.csv")
