import numpy as np
import pandas as pd

from regions import split
from risk.champion import FINAL_COLUMNS, champion

train, valid = split()
model = champion().fit(train[FINAL_COLUMNS], train["target"])
score = model.predict_proba(valid[FINAL_COLUMNS])[:, 1]
v = valid.assign(score=score)
# the cutoffs come from Jul–Sep; the measure, from Oct–Nov
early = v[v["origination_date"] < "2025-10-01"]
late = v[v["origination_date"] >= "2025-10-01"]

cut = np.quantile(early["score"], 0.60)
good = early[early["target"] == 0]
# in each region, the cutoff that refuses 35% of the good payers
cuts = good.groupby("region")["score"].quantile(0.65)
limit = late["region"].map(cuts)
rules = {"one cutoff": late["score"] <= cut,
         "by region": late["score"] <= limit}

rows = {}
for name, approve in rules.items():
    g = late.assign(approve=approve).groupby("region")
    rows[name, "approve"] = g["approve"].mean()
    rows[name, "def."] = g.apply(
        lambda d: d.loc[d["approve"], "target"].mean())
    total = late.loc[approve, "target"].mean()
    print(f"{name}: approves {approve.mean():.1%},"
          f" default of the approved {total:.2%}")
print()
print(pd.DataFrame(rows).round(3).to_string())
