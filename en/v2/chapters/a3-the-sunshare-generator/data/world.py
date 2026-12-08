"""Sunshare's world: dates, plants, the rate and the draw."""
from datetime import date, timedelta
from pathlib import Path

import numpy as np

RAW = Path("data/raw")
START = date(2026, 3, 1)
DAYS = 396                  # from 3/1/2026 to 3/31/2027
STEPS = 288                 # 5-minute readings per day
RATE = 0.9412               # $ per kWh compensated
PLANTS = {                  # manufacturer, MW, inverters
    "espanola": ("A", 2.5, 64),
    "pojoaque": ("B", 1.8, 46),
    "tesuque": ("C", 1.2, 30),
}
MEMBERS = {"espanola": 882, "pojoaque": 635,
           "tesuque": 423}
FIRMWARE = (date(2027, 2, 9), date(2027, 2, 11))  # kWh
API_V2 = date(2027, 2, 12)  # B's API starts using UTC
REREGISTERED = 39           # IDs that lose the zero
rng = np.random.default_rng(2027)


def day(d):
    return START + timedelta(days=d)


def european(value, places):
    # 1234.5 -> "1.234,5"
    text = f"{value:,.{places}f}"
    return text.translate(str.maketrans(",.", ".,"))


def months():
    d = 0
    while d < DAYS:
        today = day(d)
        start = d
        while d < DAYS and day(d).month == today.month:
            d += 1
        yield today.strftime("%Y-%m"), start, d


def save(file, lines, encoding):
    # one line per item, ending in \n on any system
    text = "\n".join(lines) + "\n"
    file.write_text(text, encoding=encoding, newline="\n")
