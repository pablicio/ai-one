"""Each inverter's daily generation, already corrected."""
import pandas as pd

from trueup.reading import (read_tesuque, read_pojoaque,
                            read_espanola)
from trueup.cleaning import espanola_in_kwh


def days_of_month(month):
    """The days of a 'YYYY-MM' month, as 'YYYY-MM-DD'."""
    start = pd.Timestamp(f"{month}-01")
    end = start + pd.offsets.MonthEnd(0)
    return [str(d.date()) for d in pd.date_range(start, end)]


def daily_generation(month):
    """kWh per inverter and per day, at the three plants, in a month."""
    a = read_espanola(month)
    date_a = (a["Date"].str[6:] + "-" + a["Date"].str[3:5]
              + "-" + a["Date"].str[:2])
    parts = [pd.DataFrame({"plant": "Española",
                            "inverter": a["Inverter"],
                            "date": date_a,
                            "kwh": espanola_in_kwh(a)})]
    for day in days_of_month(month):
        b = read_pojoaque([day])
        kwh_b = b["energy_kwh"].clip(lower=0)
        parts.append(pd.DataFrame({
            "plant": "Pojoaque", "inverter": b["inverter"],
            "date": day, "kwh": kwh_b}))
    c = read_tesuque(month)
    date_c = c["timestamp"].str[:10]
    parts.append(pd.DataFrame({"plant": "Tesuque",
                                "inverter": c["inverter"],
                                "date": date_c,
                                "kwh": c["energy_kwh"]}))
    readings = pd.concat(parts, ignore_index=True)
    key = ["plant", "inverter", "date"]
    return readings.groupby(key, as_index=False)["kwh"].sum()
