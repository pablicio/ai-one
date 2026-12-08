import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import COLUMNS, boosting, logistic

train, valid = train_valid(table())
# the last semester of training chooses when to stop
tune = train["origination_date"] >= "2025-01-01"
before, after = train[~tune], train[tune]

model = boosting(iterations=1_500)
model.fit(before[COLUMNS], before["target"])
prepare, gb = model.named_steps.values()
X_after = prepare.transform(after[COLUMNS])
curve = [roc_auc_score(after["target"], p[:, 1])
         for p in gb.staged_predict_proba(X_after)]
best = int(np.argmax(curve)) + 1
print(f"best number of trees: {best}"
      f" (AUC on tuning {max(curve):.3f})")

final = boosting(iterations=best)
final.fit(train[COLUMNS], train["target"])
base = logistic().fit(train[COLUMNS], train["target"])
print()
for name, m in [("logistic", base), ("boosting", final)]:
    score = m.predict_proba(valid[COLUMNS])[:, 1]
    auc = roc_auc_score(valid["target"], score)
    print(f"{name:9} AUC on validation {auc:.3f}")

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(range(1, len(curve) + 1), curve)
ax.axvline(best, color="gray", linestyle="--")
ax.set_xlabel("number of trees")
ax.set_ylabel("AUC on tuning")
fig.tight_layout()
fig.savefig("parada.png", dpi=300)
