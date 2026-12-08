import json
from datetime import date, timedelta
from pathlib import Path

import numpy as np

raw = Path("data/raw/inverters")
start = date(2026, 3, 1)
days = 365                 # March 2026 to February 2027
steps = 288                # 5-minute intervals per day
energy = np.full((140, days, steps), np.nan)


def european_number(text):
    return float(text.replace(".", "").replace(",", "."))


# manufacturer A, inverters 0 to 63: the value as it is in the file
for path in sorted((raw / "espanola").glob("*.csv")):
    with open(path, encoding="latin-1") as incoming:
        incoming.readline()
        incoming.readline()
        for line in incoming:
            dte, time, inv, value = line.strip().split(";")
            d, m, y = dte.split("/")
            day = (date(int(y), int(m), int(d)) - start).days
            if not 0 <= day < days:
                continue
            step = int(time[:2]) * 12 + int(time[3:]) // 5
            i = int(inv[4:]) - 1
            energy[i, day, step] = european_number(value)

# manufacturer B, inverters 64 to 109: one JSON per day
for day in range(days):
    today = start + timedelta(days=day)
    path = raw / "pojoaque" / f"{today}.json"
    body = json.loads(path.read_text(encoding="utf-8"))
    values = [r["energy_kwh"] for r in body["readings"]]
    block = np.array(values).reshape(steps, 46)
    energy[64:110, day, :] = block.T

# manufacturer C, inverters 110 to 139
for path in sorted((raw / "tesuque").glob("*.csv")):
    with open(path, encoding="utf-8-sig") as incoming:
        incoming.readline()
        for line in incoming:
            moment, inverter, value = line.strip().split(",")
            when = date.fromisoformat(moment[:10])
            day = (when - start).days
            if not 0 <= day < days:
                continue
            step = (int(moment[11:13]) * 12
                    + int(moment[14:16]) // 5)
            i = 110 + int(inverter[2:]) - 1
            energy[i, day, step] = float(value)

dest = Path("data/processed/year_readings.npy")
dest.parent.mkdir(parents=True, exist_ok=True)
np.save(dest, energy)
print(energy.shape, energy.dtype,
      f"{energy.nbytes / 1e6:.0f} MB")
print(int(np.isnan(energy).sum()), "readings missing")
