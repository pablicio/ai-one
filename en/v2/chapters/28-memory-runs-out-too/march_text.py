from pathlib import Path

import pandas as pd

from trueup.generation import days_of_month
from trueup.reading import (read_tesuque, read_pojoaque,
                            read_espanola)
from trueup.cleaning import espanola_in_kwh

month = "2027-03"
a = read_espanola(month)
b = read_pojoaque(days_of_month(month))
c = read_tesuque(month)
readings = pd.concat([
    pd.DataFrame({"plant": "Española",
                  "inverter": a["Inverter"],
                  "instant": a["Date"] + " " + a["Time"],
                  "kwh": espanola_in_kwh(a)}),
    pd.DataFrame({"plant": "Pojoaque",
                  "inverter": b["inverter"],
                  "instant": b["start"],
                  "kwh": b["energy_kwh"]}),
    pd.DataFrame({"plant": "Tesuque",
                  "inverter": c["inverter"],
                  "instant": c["timestamp"],
                  "kwh": c["energy_kwh"]}),
], ignore_index=True)

memory = readings.memory_usage(deep=True) / 1e6
print(f"{len(readings):,} readings in March")
print(memory.round(1).to_string())
print(f"total: {memory.sum():.1f} MB")
dest = Path("data/processed/march_readings.csv")
dest.parent.mkdir(exist_ok=True)
readings.to_csv(dest, index=False)
print(f"in CSV: {dest.stat().st_size / 1e6:.1f} MB")
