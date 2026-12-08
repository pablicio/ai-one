import numpy as np
from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import COLUMNS, boosting

train, _ = train_valid(table())
tune = train["origination_date"] >= "2025-01-01"
before, after = train[~tune], train[tune]

print("rate  best number  AUC on tuning")
for rate in [0.5, 0.05, 0.01]:
    model = boosting(iterations=3_000)
    model.set_params(model__learning_rate=rate)
    model.fit(before[COLUMNS], before["target"])
    prepare, gb = model.named_steps.values()
    X_after = prepare.transform(after[COLUMNS])
    curve = [roc_auc_score(after["target"], p[:, 1])
             for p in gb.staged_predict_proba(X_after)]
    best = int(np.argmax(curve)) + 1
    print(f"{rate:4} {best:14,} {max(curve):14.3f}")
