from sklearn.metrics import roc_auc_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
X, y = train[NUMERIC], train["target"]
Xv, yv = valid[NUMERIC], valid["target"]
print("neighbors  AUC on validation")
for k in [5, 25, 101, 301]:
    model = make_pipeline(StandardScaler(),
                          KNeighborsClassifier(n_neighbors=k))
    model.fit(X, y)
    auc = roc_auc_score(yv, model.predict_proba(Xv)[:, 1])
    print(f"{k:8} {auc:17.3f}")
none = KNeighborsClassifier(n_neighbors=101).fit(X, y)
auc = roc_auc_score(yv, none.predict_proba(Xv)[:, 1])
print(f"101 without standardizing: {auc:.3f}")
