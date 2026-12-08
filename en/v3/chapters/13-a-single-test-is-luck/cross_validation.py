import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import (StratifiedKFold,
                                     cross_val_score)

from risk.data import table
from risk.models import COLUMNS, logistic

t = table()
X, y = t[COLUMNS], t["target"]
folds = StratifiedKFold(n_splits=5, shuffle=True,
                        random_state=0)

# by hand: each fold is test once
aucs = []
for k, (train, test) in enumerate(folds.split(X, y), 1):
    model = logistic().fit(X.iloc[train], y.iloc[train])
    p = model.predict_proba(X.iloc[test])[:, 1]
    aucs.append(roc_auc_score(y.iloc[test], p))
    rate = y.iloc[test].mean()
    print(f"fold {k}: {len(test):,} examples,"
          f" rate {rate:.3f}, AUC {aucs[-1]:.3f}")
mean, std = np.mean(aucs), np.std(aucs)
print(f"by hand:      {mean:.3f} ± {std:.3f}")

ready = cross_val_score(logistic(), X, y, cv=folds,
                        scoring="roc_auc")
mean, std = ready.mean(), ready.std()
print(f"scikit-learn: {mean:.3f} ± {std:.3f}")
