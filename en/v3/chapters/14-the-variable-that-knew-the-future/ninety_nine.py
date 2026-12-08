from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import CATEGORICAL, COLUMNS, logistic
from leaks import WITH_DPD, logistic_with_dpd

train, valid = train_valid(table())
y = valid["target"]
models = [("with current_days_past_due", logistic_with_dpd(),
           WITH_DPD + CATEGORICAL),
          ("without current_days_past_due", logistic(), COLUMNS)]
for name, model, columns in models:
    model.fit(train[columns], train["target"])
    p = model.predict_proba(valid[columns])[:, 1]
    print(f"{name}: AUC {roc_auc_score(y, p):.3f}")
