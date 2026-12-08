from trueup.calculation import RATE
from trueup.reading import read_register, read_espanola, read_submission
from trueup.cleaning import espanola_in_kwh, normalized_id

a = read_espanola("2027-02")
spreadsheet = round(float(a["Energy"].sum() / 1000), 3)
right = round(float(espanola_in_kwh(a).sum()), 3)
print(f"Española by the spreadsheet: {spreadsheet:12,.3f} kWh")
print(f"Española corrected:          {right:12,.3f} kWh")

reg = read_register()
plant = reg[(reg["Status"] == "Active")
            & (reg["Plant"] == "Española")]
kwh = (right * plant["Share (%)"] / 100).round(2)
correct = (kwh * RATE).round(2)

submission = read_submission("2027-02")
key = normalized_id(submission["Member ID"])
sent = submission.set_index(key)["Amount"]
ids = normalized_id(plant["Member ID"])
dispatched = sent.loc[ids].to_numpy()
difference = abs(dispatched - correct)
print(f"{len(plant)} Española members")
print(f"credit that was missing: $ {difference.sum():,.2f}")
