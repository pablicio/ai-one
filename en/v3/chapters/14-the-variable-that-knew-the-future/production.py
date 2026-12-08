from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import CATEGORICAL
from leaks import WITH_DPD, logistic_with_dpd

train, valid = train_valid(table())
columns = WITH_DPD + CATEGORICAL
model = logistic_with_dpd().fit(train[columns],
                                train["target"])
# on the day of the application, nobody is late on the new loan
on_apply = valid[columns].assign(current_days_past_due=0)
p = model.predict_proba(on_apply)[:, 1]
auc = roc_auc_score(valid["target"], p)
print(f"AUC on the day of the application: {auc:.3f}")
print(f"mean probability:  {p.mean():.1%}"
      f" (actual: {valid['target'].mean():.1%})")
print(f"highest probability: {p.max():.1%}")
