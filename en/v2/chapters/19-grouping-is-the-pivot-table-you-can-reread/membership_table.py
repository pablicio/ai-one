from pathlib import Path

import pandas as pd

from trueup.generation import daily_generation

months = [f"2026-{m:02d}" for m in range(3, 13)]
months += ["2027-01", "2027-02"]
year = pd.concat([daily_generation(month) for month in months],
                ignore_index=True)
out = Path("data/processed")
out.mkdir(parents=True, exist_ok=True)
year.to_csv(out / "daily_generation.csv", index=False)

year["month"] = year["date"].str[:7]
table = year.pivot_table(index="month", columns="plant",
                         values="kwh", aggfunc="sum",
                         margins=True, margins_name="total")
mwh = (table / 1000).round(1)
print(mwh.to_string())
print(f"sum of the readings: {year['kwh'].sum() / 1000:.1f} MWh")
