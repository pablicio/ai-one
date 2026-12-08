import pandas as pd
from sklearn.metrics import roc_auc_score

from by_region import by_region
from regions import split
from risk.champion import FINAL_COLUMNS, champion

train, valid = split()
side = {}
for name, columns in [("without", FINAL_COLUMNS),
                      ("with", FINAL_COLUMNS + ["prefix"])]:
    model = champion().fit(train[columns], train["target"])
    score = model.predict_proba(valid[columns])[:, 1]
    auc = roc_auc_score(valid["target"], score)
    print(f"{name} the prefix: AUC {auc:.4f}")
    side[name] = by_region(valid, score)["approve"]

approve = pd.DataFrame(side).sort_values("without")
print("\napproval by region")
print(approve.round(3).to_string())
gap = approve.max() - approve.min()
print(f"\ndistance between the highest and the lowest: "
      f"{gap['without']:.1%} without, {gap['with']:.1%} with")
