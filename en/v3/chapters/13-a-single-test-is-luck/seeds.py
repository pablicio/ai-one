from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

from risk.data import table
from risk.models import COLUMNS, logistic

t = table()
aucs = []
for seed in range(10):
    X_tr, X_te, y_tr, y_te = train_test_split(
        t[COLUMNS], t["target"], test_size=0.25,
        random_state=seed, stratify=t["target"])
    model = logistic().fit(X_tr, y_tr)
    p = model.predict_proba(X_te)[:, 1]
    aucs.append(roc_auc_score(y_te, p))
print(" ".join(f"{a:.3f}" for a in aucs))
print(f"from {min(aucs):.3f} to {max(aucs):.3f}")
