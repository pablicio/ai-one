from sklearn.metrics import precision_score, recall_score

from early import split
from risk.models import COLUMNS, logistic

train, valid = split()
y = valid["early"]
model = logistic().fit(train[COLUMNS], train["early"])
score = model.predict_proba(valid[COLUMNS])[:, 1]

print("thresh  flagged  precision  recall")
for thresh in [0.5, 0.10, 0.05, 0.03]:
    flags = score >= thresh
    prec = precision_score(y, flags)
    rec = recall_score(y, flags)
    n = flags.sum()
    print(f"{thresh:6} {n:10,} {prec:9.1%} {rec:10.0%}")
