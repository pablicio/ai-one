import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import (StratifiedKFold,
                                     cross_val_score)
from sklearn.pipeline import make_pipeline

from risk.data import table, train_valid

train, _ = train_valid(table())
y = train["target"].to_numpy()
draw = np.random.default_rng(0)
noise = draw.normal(size=(len(y), 2000))  # pure chance
folds = StratifiedKFold(5, shuffle=True, random_state=0)

# wrong: chooses the 20 "best" looking at the whole table
selector = SelectKBest(f_classif, k=20)
chosen = selector.fit_transform(noise, y)
wrong = cross_val_score(LogisticRegression(), chosen, y,
                        cv=folds, scoring="roc_auc")
# right: the choice is part of the model, inside each fold
model = make_pipeline(SelectKBest(f_classif, k=20),
                      LogisticRegression())
right = cross_val_score(model, noise, y, cv=folds,
                        scoring="roc_auc")
print(f"choosing before splitting: AUC {wrong.mean():.3f}")
print(f"choosing inside the fold:  AUC {right.mean():.3f}")
