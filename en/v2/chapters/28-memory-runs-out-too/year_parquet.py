from pathlib import Path

import pandas as pd

from trueup.readings import month_readings

months = pd.period_range("2026-03", "2027-02", freq="M")
year = pd.concat([month_readings(str(month)) for month in months],
                ignore_index=True)
dest = Path("data/processed/year_readings.parquet")
year.to_parquet(dest)
memory = year.memory_usage(deep=True).sum() / 1e6
print(f"{len(year):,} readings, {memory:.0f} MB in memory")
print(f"types: {', '.join(str(t) for t in year.dtypes)}")
print(f"in Parquet: {dest.stat().st_size / 1e6:.1f} MB")
