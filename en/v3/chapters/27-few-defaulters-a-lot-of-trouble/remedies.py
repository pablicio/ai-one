import pandas as pd
from sklearn.metrics import (average_precision_score,
                             precision_score, recall_score,
                             roc_auc_score)

from early import split
from risk.models import COLUMNS, logistic

train, valid = split()
y = valid["early"]
pos = train[train["early"] == 1]
neg = train[train["early"] == 0]


def train_it(t, **knobs):
    model = logistic().set_params(**knobs)
    return model.fit(t[COLUMNS], t["early"])


# each remedy: a model trained a different way
copies = pos.sample(len(neg), replace=True, random_state=0)
fewer = neg.sample(len(pos), random_state=0)
models = {
    "nothing": train_it(train),
    "class weight": train_it(train,
                             model__class_weight="balanced"),
    "oversampling": train_it(pd.concat([neg, copies])),
    "undersampling": train_it(pd.concat([fewer, pos])),
}
print("remedy           AUC    PR  mean  prec. recall")
for name, model in models.items():
    score = model.predict_proba(valid[COLUMNS])[:, 1]
    flags = score >= 0.5
    auc = roc_auc_score(y, score)
    pr = average_precision_score(y, score)
    prec = precision_score(y, flags)
    print(f"{name:16} {auc:5.3f} {pr:5.3f} {score.mean():6.1%}"
          f" {prec:5.1%} {recall_score(y, flags):5.0%}")
