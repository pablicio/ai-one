"""The three inverter manufacturers' files."""
import json
from datetime import datetime, timedelta

import numpy as np

from sky import PROFILE
from world import (API_V2, RAW, DAYS, FIRMWARE, STEPS, european,
                   day, save, months, rng)


def write_a(energy):
    folder = RAW / "inverters" / "espanola"
    folder.mkdir(parents=True, exist_ok=True)
    n = energy.shape[2]
    names = [f"INV-{i + 1:02d}" for i in range(n)]
    for month, start, end in months():
        lines = ["Española Plant;Manufacturer A;"
                 "Monthly export",
                 "Date;Time;Inverter;Energy"]
        for d in range(start, end):
            today = day(d)
            in_kwh = FIRMWARE[0] <= today <= FIRMWARE[1]
            date_s = today.strftime("%d/%m/%Y")
            for p in range(STEPS):
                time = f"{p // 12:02d}:{p % 12 * 5:02d}"
                for i, name in enumerate(names):
                    kwh = energy[d, p, i]
                    value = (european(kwh, 4) if in_kwh
                             else european(kwh * 1000, 1))
                    lines.append(
                        f"{date_s};{time};{name};{value}")
        file = folder / f"espanola_{month}.csv"
        save(file, lines, "latin-1")


def write_b(energy):
    folder = RAW / "inverters" / "pojoaque"
    folder.mkdir(parents=True, exist_ok=True)
    n = energy.shape[2]
    names = [f"B-{i + 1:02d}" for i in range(n)]
    for d in range(DAYS):
        today = day(d)
        v2 = today >= API_V2
        midnight = datetime(today.year, today.month, today.day)
        readings = []
        for p in range(STEPS):
            start = midnight + timedelta(minutes=5 * p)
            if v2:
                utc = start + timedelta(hours=3)
                stamp = utc.strftime("%Y-%m-%dT%H:%M:%SZ")
            else:
                stamp = start.strftime("%Y-%m-%dT%H:%M:%S")
            for i, name in enumerate(names):
                kwh = float(energy[d, p, i])
                if PROFILE[d, p] == 0:
                    kwh = -0.0008             # nighttime use
                readings.append({"inverter": name,
                                 "start": stamp,
                                 "energy_kwh": kwh})
        body = {"plant": "Pojoaque",
                "api_version": "2" if v2 else "1",
                "readings": readings}
        file = folder / f"{today.isoformat()}.json"
        file.write_text(json.dumps(body), encoding="utf-8")


def write_c(energy):
    folder = RAW / "inverters" / "tesuque"
    folder.mkdir(parents=True, exist_ok=True)
    n = energy.shape[2]
    names = [f"C-{i + 1:02d}" for i in range(n)]
    down = set()                     # hours without internet
    for d in rng.choice(np.arange(60, 200), 9, replace=False):
        start = int(rng.integers(60, 180))
        duration = int(rng.integers(12, 48))
        for p in range(start, start + duration):
            down.add((int(d), p))
    for month, start, end in months():
        lines = ["timestamp,inverter,energy_kwh"]
        for d in range(start, end):
            today = day(d)
            for p in range(STEPS):
                if (d, p) in down:
                    continue
                time = f"{p // 12:02d}:{p % 12 * 5:02d}:00"
                for i, name in enumerate(names):
                    lines.append(f"{today} {time},{name},"
                                 f"{energy[d, p, i]:.4f}")
        file = folder / f"tesuque_{month}.csv"
        save(file, lines, "utf-8-sig")
    return down
