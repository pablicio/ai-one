import numpy as np
import pandas as pd

from regions import split
from risk.champion import FINAL_COLUMNS, champion


def by_region(valid, score, fraction=0.60):
    """Approves the lowest-risk fraction and measures each region."""
    v = valid.assign(approve=score <= np.quantile(score, fraction))
    good = v["target"] == 0
    return pd.DataFrame({
        "applications": v.groupby("region").size(),
        "default": v.groupby("region")["target"].mean(),
        "approve": v.groupby("region")["approve"].mean(),
        "good refused": (~v["approve"])[good]
        .groupby(v["region"]).mean()})


if __name__ == "__main__":
    train, valid = split()
    model = champion()
    model.fit(train[FINAL_COLUMNS], train["target"])
    score = model.predict_proba(valid[FINAL_COLUMNS])[:, 1]
    tab = by_region(valid, score)
    print(tab.round(3).sort_values("approve").to_string())
