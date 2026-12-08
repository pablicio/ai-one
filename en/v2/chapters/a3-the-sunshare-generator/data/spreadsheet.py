"""Marlene's spreadsheet: TRUEUP_FINAL_v7_THIS_TIME.xlsx."""
from datetime import datetime

from openpyxl import Workbook

from register import freeze_zip
from ged import sent_id, credits, generation
from world import RAW, rng

PLANT_NAMES = {"espanola": "Española",
               "pojoaque": "Pojoaque",
               "tesuque": "Tesuque"}


def write_spreadsheet(people, energy, present):
    # February's true-up as the spreadsheet calculated it
    february = (337, 365)
    used = generation(energy, present, *february,
                      spreadsheet=True)
    sent = credits(people, used)
    wb = Workbook()
    par = wb.active
    par.title = "Parameters"
    par.append(["Plant", "Month's generation (kWh)"])
    for plant, name in PLANT_NAMES.items():
        par.append([name, used[plant]])
    par.append([])
    par.append(["Rate ($/kWh)", 0.9412])
    visible = wb.create_sheet("True-up")
    hidden = wb.create_sheet("DO NOT DELETE")
    hidden.sheet_state = "hidden"
    header = ["Member ID", "Name", "Plant", "Share (%)", "kWh",
              "$"]
    visible.append(header)
    hidden.append(header)
    pasted = set(int(i) for i in
                 rng.choice(len(people), 14, replace=False))
    for i, p in enumerate(people):
        n = i + 2
        plant = PLANT_NAMES[p["plant"]]
        lookup = f"VLOOKUP(C{n},Parameters!$A$2:$B$4,2,0)"
        kwh = f"=ROUND({lookup}*D{n}/100,2)"
        dollars = f"=ROUND(E{n}*Parameters!$B$6,2)"
        hidden.append([sent_id(p), p["name"], plant,
                       p["share"], kwh, dollars])
        if i in pasted:             # November's value pasted
            factor = rng.uniform(0.8, 1.2)
            kwh = round(sent[p["member_id"]][0] * factor, 2)
            dollars = round(kwh * 0.9412, 2)
        visible.append([sent_id(p), p["name"], plant,
                        p["share"], kwh, dollars])
    wb.properties.creator = "Marlene"
    wb.properties.created = datetime(2026, 9, 14, 17, 52)
    file = RAW / "TRUEUP_FINAL_v7_THIS_TIME.xlsx"
    wb.save(file)
    freeze_zip(file)
