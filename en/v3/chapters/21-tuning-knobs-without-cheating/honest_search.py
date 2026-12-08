import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import PredefinedSplit
from sklearn.model_selection import RandomizedSearchCV

from knobs import KNOBS, COL
from risk.data import seal, table, train_valid
from risk.purpose import with_debt
from risk.models import boosting

unlocked, test = seal(with_debt(table()))
train, valid = train_valid(unlocked)
# -1: only trains; 0: is validation. One split only, in time.
fold = np.where(unlocked.index.isin(valid.index), 0, -1)

search = RandomizedSearchCV(boosting(), KNOBS, n_iter=60,
                            scoring="roc_auc",
                            cv=PredefinedSplit(fold),
                            random_state=0)
search.fit(unlocked[COL], unlocked["target"])

for name, value in search.best_params_.items():
    print(f"{name.removeprefix('model__'):18} {value:.4g}")
print(f"\nAUC on validation: {search.best_score_:.3f}")

# the only time the test is opened
score = search.predict_proba(test[COL])[:, 1]
auc = roc_auc_score(test["target"], score)
print(f"AUC on test:       {auc:.3f}")
