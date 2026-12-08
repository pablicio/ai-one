import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.frozen import FrozenEstimator
from sklearn.metrics import roc_auc_score

from reliability import balanced
from risk.data import table, train_valid
from risk.models import COLUMNS

train, valid = train_valid(table())
start = pd.Timestamp("2025-01-01")
recent = train["origination_date"] >= start
old, calib = train[~recent], train[recent]
model = balanced().fit(old[COLUMNS], old["target"])
y = valid["target"]
p = model.predict_proba(valid[COLUMNS])[:, 1]
print(f"uncalibrated  AUC {roc_auc_score(y, p):.4f}")
for method in ["sigmoid", "isotonic"]:
    c = CalibratedClassifierCV(FrozenEstimator(model),
                               method=method)
    c.fit(calib[COLUMNS], calib["target"])
    q = c.predict_proba(valid[COLUMNS])[:, 1]
    print(f"{method:13} AUC {roc_auc_score(y, q):.4f}")
