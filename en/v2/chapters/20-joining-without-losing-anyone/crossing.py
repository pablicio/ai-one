import pandas as pd

from trueup.reading import read_register, read_submission
from trueup.cleaning import normalized_id

ged = pd.read_csv("data/raw/ged/compensation/"
                  "compensation_2027-02.csv", sep=";",
                  encoding="latin-1", decimal=",",
                  thousands=".", dtype={"Member ID": "string"})

# 1. active register x GED: one member, one row
reg = read_register()
active = reg[reg["Status"] == "Active"].copy()
active["id"] = normalized_id(active["Member ID"])
ged["id"] = normalized_id(ged["Member ID"])
check = active.merge(ged[["id", "Amount ($)"]], on="id",
                       how="outer", validate="one_to_one",
                       indicator=True)
print(check["_merge"].value_counts().to_dict())

# 2. submission x GED by the digits as they were sent
submission = read_submission("2027-02")
submission["key"] = (submission["Member ID"]
                  .str.replace(r"\D", "", regex=True))
ged["key"] = ged["Member ID"].str.replace(r"\D", "", regex=True)
sides = submission.merge(ged[["key", "Name", "Amount ($)"]],
                    on="key", how="outer", indicator=True,
                    validate="one_to_one",
                    suffixes=("", "_ged"))
only_sub = sides[sides["_merge"] == "left_only"]
only_ged = sides[sides["_merge"] == "right_only"]
print(len(only_sub), "submission IDs GED did not find:",
      f"$ {only_sub['Amount'].sum():,.2f}")
print(len(only_ged), "GED rows with no match in the submission:",
      f"$ {only_ged['Amount ($)'].sum():,.2f}")
print(only_ged.sort_values("Amount ($)", ascending=False)
      [["key", "Name_ged", "Amount ($)"]].head(3))
