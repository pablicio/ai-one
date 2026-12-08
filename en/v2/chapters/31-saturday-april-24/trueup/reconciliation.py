"""What GED applied against what it should have applied."""
import pandas as pd

from trueup.calculation import RATE
from trueup.generation import daily_generation
from trueup.reading import RAW, read_register
from trueup.cleaning import normalized_id

HQ = "SUNSHARE CO-OP HQ"


def owed(month):
    """The corrected generation and each one's right credit."""
    generation = daily_generation(month).groupby("plant")["kwh"]
    generation = generation.sum().round(3)
    reg = read_register()
    active = reg[reg["Status"] == "Active"]
    kwh = (active["Plant"].map(generation) * active["Share (%)"]
           / 100).round(2)
    right = pd.DataFrame({
        "id": normalized_id(active["Member ID"]),
        "name": active["Name"], "plant": active["Plant"],
        "kwh": kwh, "dollars": (kwh * RATE).round(2)})
    return generation, right


def applied(month):
    """GED's compensation file: members and headquarters."""
    file = RAW / f"ged/compensation/compensation_{month}.csv"
    ged = pd.read_csv(file, sep=";", encoding="latin-1",
                      decimal=",", thousands=".",
                      dtype={"Member ID": "string"})
    is_hq = ged["Name"] == HQ
    members = ged[~is_hq].assign(
        id=normalized_id(ged.loc[~is_hq, "Member ID"]))
    return members, ged[is_hq].iloc[0]


def reconcile(month):
    """What each member was short, and the headquarters row."""
    generation, right = owed(month)
    members, hq = applied(month)
    side = right.merge(members, on="id",
                       validate="one_to_one")
    kwh = side["kwh"] - side["kWh compensated"]
    return {"side": side,
            "missing": side["dollars"] - side["Amount ($)"],
            "missing_kwh": kwh.sum(),
            "leftover_kwh": generation.sum() - side["kwh"].sum(),
            "hq_dollars": hq["Amount ($)"],
            "hq_kwh": hq["kWh compensated"]}
