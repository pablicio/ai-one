import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.frozen import FrozenEstimator
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss

from reliability import balanced, by_band
from risk.data import table, train_valid
from risk.models import COLUMNS

train, valid = train_valid(table())
start = pd.Timestamp("2025-01-01")
recent = train["origination_date"] >= start
old, calib = train[~recent], train[recent]
print(f"fit: {len(old):,}  calibration: {len(calib):,}"
      f"  validation: {len(valid):,}")

model = balanced().fit(old[COLUMNS], old["target"])
p_cal = model.predict_proba(calib[COLUMNS])[:, 1]
p = model.predict_proba(valid[COLUMNS])[:, 1]
y = valid["target"].to_numpy()


def logit(p):
    return np.log(p / (1 - p)).reshape(-1, 1)


# Platt by hand: a logistic on the logit of the probability
platt = LogisticRegression(C=np.inf).fit(logit(p_cal),
                                         calib["target"])
a, b = platt.coef_[0, 0], platt.intercept_[0]
print(f"Platt: p' = sigmoid({a:.3f} x logit(p) {b:+.3f})")
p_platt = platt.predict_proba(logit(p))[:, 1]
calibrated = {"uncalibrated": p, "Platt by hand": p_platt}
for method in ["sigmoid", "isotonic"]:
    c = CalibratedClassifierCV(FrozenEstimator(model),
                               method=method)
    c.fit(calib[COLUMNS], calib["target"])
    calibrated[method] = c.predict_proba(valid[COLUMNS])[:, 1]

print("\nmethod         Brier   predicted mean")
for name, q in calibrated.items():
    print(f"{name:13} {brier_score_loss(y, q):.4f}"
          f"   {q.mean():13.1%}")
print(f"{'actual':13}           {y.mean():13.1%}")

fig, ax = plt.subplots(figsize=(5, 5))
for name in ["uncalibrated", "sigmoid"]:
    t = by_band(calibrated[name], y)
    ax.plot(t["predicted"], t["actual"], marker="o", label=name)
ax.plot([0, 0.7], [0, 0.7], linestyle="--", color="gray",
        label="perfect calibration")
ax.set_xlabel("predicted probability")
ax.set_ylabel("fraction that reached 90 days")
ax.set_title("Reliability diagram")
ax.legend()
fig.tight_layout()
fig.savefig("confiabilidade.png", dpi=300)
