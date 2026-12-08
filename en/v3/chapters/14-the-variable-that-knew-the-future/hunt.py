from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
suspects = NUMERIC + ["current_days_past_due", "outstanding_balance"]
scores = {}
for column in suspects:
    auc = roc_auc_score(train["target"], train[column])
    scores[column] = max(auc, 1 - auc)
print("column                  AUC alone")
for column, auc in sorted(scores.items(), key=lambda x: -x[1]):
    print(f"{column:23} {auc:11.3f}")
