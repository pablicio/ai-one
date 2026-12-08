from sklearn.model_selection import (StratifiedGroupKFold,
                                     cross_val_score)

from risk.data import table
from risk.models import COLUMNS, logistic

t = table()
folds = StratifiedGroupKFold(n_splits=5, shuffle=True,
                             random_state=0)
aucs = cross_val_score(logistic(), t[COLUMNS], t["target"],
                       cv=folds, groups=t["customer_id"],
                       scoring="roc_auc")
print(f"each customer in one fold only: {aucs.mean():.3f}"
      f" ± {aucs.std():.3f}")
