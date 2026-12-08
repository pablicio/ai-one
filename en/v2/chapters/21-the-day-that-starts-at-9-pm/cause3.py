import pandas as pd

from trueup.calculation import RATE
from trueup.timezone import pojoaque_local
from trueup.generation import days_of_month
from trueup.reading import (read_register, read_pojoaque,
                            read_submission)
from trueup.cleaning import normalized_id

days = ["2027-01-31"] + days_of_month("2027-02") + ["2027-03-01"]
b = read_pojoaque(days)
positive = b["energy_kwh"].clip(lower=0)

# as the macro did: the written time, 5 a.m. to 7 p.m. window
written = pd.to_datetime(b["start"].str.removesuffix("Z"))
in_month = written.dt.strftime("%Y-%m") == "2027-02"
window = (written.dt.hour >= 5) & (written.dt.hour < 19)
spreadsheet = round(float(positive[in_month & window].sum()), 3)

# as it should be: the instant, on the loggers
local = pojoaque_local(b["start"])
right = round(float(positive[local.dt.month == 2].sum()), 3)
print(f"Pojoaque by the macro: {spreadsheet:11,.2f} kWh")
print(f"Pojoaque right:        {right:11,.2f} kWh")

reg = read_register()
plant = reg[(reg["Status"] == "Active")
            & (reg["Plant"] == "Pojoaque")]
correct = ((right * plant["Share (%)"] / 100).round(2)
         * RATE).round(2)
submission = read_submission("2027-02")
key = normalized_id(submission["Member ID"])
sent = submission.set_index(key)["Amount"]
dispatched = sent.loc[normalized_id(plant["Member ID"])].to_numpy()
missing = abs(dispatched - correct).sum()
print(f"{len(plant)} Pojoaque members")
print(f"credit that was missing: $ {missing:,.2f}")
