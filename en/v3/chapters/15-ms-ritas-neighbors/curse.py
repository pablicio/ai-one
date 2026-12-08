import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
draw = np.random.default_rng(0)
print("noise columns    AUC on validation")
for extra in [0, 10, 50, 200]:
    A = np.hstack([train[NUMERIC].to_numpy(),
                   draw.normal(size=(len(train), extra))])
    B = np.hstack([valid[NUMERIC].to_numpy(),
                   draw.normal(size=(len(valid), extra))])
    knn = KNeighborsClassifier(n_neighbors=101)
    model = make_pipeline(StandardScaler(), knn)
    model.fit(A, train["target"])
    p = model.predict_proba(B)[:, 1]
    auc = roc_auc_score(valid["target"], p)
    print(f"{extra:17} {auc:17.3f}")
