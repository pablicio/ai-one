import numpy as np
import pandas as pd
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import PredefinedSplit

from knobs import COL
from risk.data import seal, table, train_valid
from risk.purpose import with_debt
from risk.models import boosting

unlocked, _ = seal(with_debt(table()))
train, valid = train_valid(unlocked)
fold = np.where(unlocked.index.isin(valid.index), 0, -1)

grid = {"model__max_depth": [1, 2, 3],
        "model__learning_rate": [0.05, 0.1, 0.2]}
search = GridSearchCV(boosting(iterations=325), grid,
                      scoring="roc_auc",
                      cv=PredefinedSplit(fold))
search.fit(unlocked[COL], unlocked["target"])

r = pd.DataFrame(search.cv_results_["params"])
r.columns = ["rate", "depth"]
r["AUC"] = search.cv_results_["mean_test_score"].round(3)
print(r.pivot(index="depth", columns="rate",
              values="AUC"))
