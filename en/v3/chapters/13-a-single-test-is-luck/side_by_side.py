import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import (StratifiedKFold,
                                     cross_val_score)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from risk.data import table
from risk.models import COLUMNS, logistic

FINANCIAL = ["amount", "installments", "declared_revenue",
             "burden", "previous_delinquencies",
             "age"]
t = table()
folds = StratifiedKFold(n_splits=5, shuffle=True,
                        random_state=0)
simple = make_pipeline(StandardScaler(),
                       LogisticRegression(max_iter=5_000))
a = cross_val_score(logistic(), t[COLUMNS], t["target"],
                    cv=folds, scoring="roc_auc")
b = cross_val_score(simple, t[FINANCIAL], t["target"],
                    cv=folds, scoring="roc_auc")
print("fold   full      financial  difference")
for k, (x, z) in enumerate(zip(a, b), 1):
    print(f"{k:5} {x:9.3f} {z:11.3f} {x - z:10.3f}")
d = a - b
print(f"mean difference {d.mean():.3f}, smallest {d.min():.3f}")
