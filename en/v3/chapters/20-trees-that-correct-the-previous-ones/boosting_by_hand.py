import numpy as np
from sklearn.metrics import log_loss, roc_auc_score
from sklearn.tree import DecisionTreeRegressor

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
X, y = train[NUMERIC], train["target"].to_numpy()
Xv, yv = valid[NUMERIC], valid["target"].to_numpy()


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# the starting point: the log-odds of the mean, the same for everyone
start = np.log(y.mean() / (1 - y.mean()))
F, Fv = np.full(len(y), start), np.full(len(yv), start)
STEP = 2.0
print("trees  train loss       AUC validation")
print(f"{0:7} {log_loss(y, sigmoid(F)):16.4f} {0.5:14.3f}")
for m in range(1, 201):
    residual = y - sigmoid(F)      # what is still left to get right
    tree = DecisionTreeRegressor(max_depth=2, random_state=0)
    tree.fit(X, residual)
    F += STEP * tree.predict(X)
    Fv += STEP * tree.predict(Xv)
    if m in (1, 2, 3, 10, 50, 200):
        loss = log_loss(y, sigmoid(F))
        auc = roc_auc_score(yv, Fv)
        print(f"{m:7} {loss:16.4f} {auc:14.3f}")
