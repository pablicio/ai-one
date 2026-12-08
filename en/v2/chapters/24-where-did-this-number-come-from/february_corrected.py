from pathlib import Path

import pandas as pd

from trueup import manifest
from trueup.calculation import RATE
from trueup.generation import daily_generation
from trueup.reading import RAW, read_register
from trueup.cleaning import normalized_id

readings = daily_generation("2027-02")
by_plant = readings.groupby("plant")["kwh"].sum().round(3)
reg = read_register()
active = reg[reg["Status"] == "Active"]
generation = active["Plant"].map(by_plant)
kwh = (generation * active["Share (%)"] / 100).round(2)
trueup = pd.DataFrame({"Member ID": normalized_id(active["Member ID"]),
                       "Name": active["Name"], "kWh": kwh,
                       "Amount": (kwh * RATE).round(2)})

output = Path("data/processed/trueup_2027-02_corrected.csv")
output.parent.mkdir(exist_ok=True)
trueup.to_csv(output, index=False)
inputs = [RAW / "member_register.xlsx",
            *sorted(RAW.glob("inverters/*/*2027-02*"))]
source = manifest.record_source(output, inputs,
                                    "february_corrected.py")
total = trueup["Amount"].sum()
print(f"{len(trueup)} members, ${total:,.2f}")
n = len(source["inputs"])
print(f"{n} inputs recorded in {output.name}.source.json")
