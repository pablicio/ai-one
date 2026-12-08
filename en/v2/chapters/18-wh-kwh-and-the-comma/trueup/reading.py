"""The raw sources, each in its own format."""
import json
from pathlib import Path

import pandas as pd

RAW = Path("data/raw")


def read_espanola(month):
    """Manufacturer A: Latin-1, ';', values in Wh."""
    folder = RAW / "inverters/espanola"
    path = folder / f"espanola_{month}.csv"
    return pd.read_csv(path, sep=";", skiprows=1,
                       encoding="latin-1", decimal=",",
                       thousands=".")


def read_pojoaque(days):
    """Manufacturer B: one JSON from the API per day."""
    folder = RAW / "inverters/pojoaque"
    parts = []
    for day in days:
        path = folder / f"{day}.json"
        body = json.loads(path.read_text(encoding="utf-8"))
        parts.append(pd.DataFrame(body["readings"]))
    return pd.concat(parts, ignore_index=True)


def read_tesuque(month):
    """Manufacturer C: UTF-8 with BOM, kWh."""
    folder = RAW / "inverters/tesuque"
    return pd.read_csv(folder / f"tesuque_{month}.csv",
                       encoding="utf-8-sig")


def read_register():
    return pd.read_excel(RAW / "member_register.xlsx",
                         dtype={"Member ID": "string"})


def read_submission(month):
    return pd.read_csv(RAW / "submissions" / f"trueup_{month}.csv",
                       sep=";", decimal=",", thousands=".",
                       dtype={"Member ID": "string"})
