import pandas as pd

from trueup.reading import read_register
from trueup.cleaning import normalized_id

ged = pd.read_csv("data/raw/ged/compensation/"
                  "compensation_2027-02.csv", sep=";",
                  encoding="latin-1", decimal=",",
                  thousands=".", dtype={"Member ID": "string"})
reg = read_register()
active = reg[reg["Status"] == "Active"].copy()
active["id"] = normalized_id(active["Member ID"])
ged["id"] = normalized_id(ged["Member ID"])
assert active["id"].is_unique
joined = active.merge(ged[["id", "Amount ($)"]], on="id",
                     how="outer", indicator=True)
assert len(joined) == len(active) + 1      # headquarters
assert (joined["_merge"] != "left_only").all()
print("join checked:", len(joined), "rows")
