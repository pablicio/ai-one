from sklearn.metrics import (confusion_matrix, precision_score,
                             recall_score)

from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
yv = valid["target"]

cutoff = 0.15
refuse = (p >= cutoff).astype(int)
tn, fp, fn, tp = confusion_matrix(yv, refuse).ravel()
print(f"cutoff {cutoff:.0%}: refuses {refuse.mean():.1%}")
print(f"  TP {tp:5,}   FP {fp:5,}")
print(f"  FN {fn:5,}   TN {tn:5,}")
print(f"precision by hand:  {tp / (tp + fp):.3f}"
      f"   scikit-learn: {precision_score(yv, refuse):.3f}")
print(f"recall by hand:     {tp / (tp + fn):.3f}"
      f"   scikit-learn: {recall_score(yv, refuse):.3f}")
