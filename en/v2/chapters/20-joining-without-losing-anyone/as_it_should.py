import pandas as pd

from trueup.reading import read_submission
from trueup.cleaning import normalized_id

ged = pd.read_csv("data/raw/ged/compensation/"
                  "compensation_2027-02.csv", sep=";",
                  encoding="latin-1", decimal=",",
                  thousands=".", dtype={"Member ID": "string"})
submission = read_submission("2027-02")
submission["key"] = normalized_id(submission["Member ID"])
ged["key"] = normalized_id(ged["Member ID"])
sides = submission.merge(ged[["key", "Amount ($)"]], on="key",
                    how="outer", indicator=True,
                    validate="one_to_one")
print(sides["_merge"].value_counts().to_dict())
