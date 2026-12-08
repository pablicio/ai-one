"""Five-minute readings from the three plants, in one table."""
import pandas as pd

from trueup.timezone import TZ, pojoaque_local
from trueup.generation import days_of_month
from trueup.reading import (read_tesuque, read_pojoaque,
                            read_espanola)
from trueup.cleaning import espanola_in_kwh

PLANTS = ["Española", "Pojoaque", "Tesuque"]


def month_readings(month):
    """plant, inverter, instant on the loggers and kWh, with
    types that save memory."""
    a = read_espanola(month)
    instant_a = pd.to_datetime(a["Date"] + " " + a["Time"],
                                format="%d/%m/%Y %H:%M")
    b = read_pojoaque(days_of_month(month))
    c = read_tesuque(month)
    parts = [
        ("Española", a["Inverter"],
         instant_a.dt.tz_localize(TZ), espanola_in_kwh(a)),
        ("Pojoaque", b["inverter"],
         pojoaque_local(b["start"]), b["energy_kwh"]),
        ("Tesuque", c["inverter"],
         pd.to_datetime(c["timestamp"]).dt.tz_localize(TZ),
         c["energy_kwh"]),
    ]
    table = pd.concat(
        [pd.DataFrame({"plant": u, "inverter": inv,
                       "instant": inst, "kwh": kwh})
         for u, inv, inst, kwh in parts], ignore_index=True)
    types = {"plant": pd.CategoricalDtype(PLANTS),
             "inverter": "category"}
    return table.astype(types)
