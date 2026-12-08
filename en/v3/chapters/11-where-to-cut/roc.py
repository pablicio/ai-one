import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import (average_precision_score,
                             roc_auc_score,
                             roc_curve)

from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
y = valid["target"].to_numpy()

# by hand: in how many (bad, good) pairs the bad one has a higher score
bad, good = p[y == 1], p[y == 0]
higher = (bad[:, None] > good[None, :]).mean()
tie = (bad[:, None] == good[None, :]).mean()
print(f"bad × good pairs: {len(bad) * len(good):,}")
print(f"AUC by hand:      {higher + tie / 2:.4f}")
print(f"AUC sklearn:      {roc_auc_score(y, p):.4f}")
print(f"average precision: {average_precision_score(y, p):.4f}"
      f"   (base rate {y.mean():.4f})")

fpr, tpr, _ = roc_curve(y, p)
fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(fpr, tpr, label="logistic")
ax.plot([0, 1], [0, 1], linestyle="--", color="gray",
        label="coin flip")
ax.set_xlabel("good ones refused (false-positive rate)")
ax.set_ylabel("bad ones found (recall)")
ax.set_title("ROC curve on validation")
ax.legend()
fig.tight_layout()
fig.savefig("roc.png", dpi=300)
