from sklearn.metrics import roc_auc_score
from sklearn.model_selection import TimeSeriesSplit

from risk.data import table
from risk.models import COLUMNS, logistic

t = table().sort_values("origination_date")
t = t.reset_index(drop=True)
X, y, date = t[COLUMNS], t["target"], t["origination_date"]

print("train through  test from     through     AUC")
aucs = []
for train, test in TimeSeriesSplit(n_splits=5).split(X):
    model = logistic().fit(X.iloc[train], y.iloc[train])
    p = model.predict_proba(X.iloc[test])[:, 1]
    aucs.append(roc_auc_score(y.iloc[test], p))
    end = date.iloc[train[-1]].date()
    start = date.iloc[test[0]].date()
    until = date.iloc[test[-1]].date()
    print(f"{end}   {start}   {until}   {aucs[-1]:.3f}")
mean = sum(aucs) / len(aucs)
print(f"mean {mean:.3f},"
      f" from {min(aucs):.3f} to {max(aucs):.3f}")
