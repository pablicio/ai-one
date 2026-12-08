import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

from risk.target import portfolio
from risk.data import with_features, table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
e = portfolio()
cida = with_features(e[e["customer_id"] == "C00000"].tail(1))

forest = RandomForestClassifier(n_estimators=500,
                                min_samples_leaf=50,
                                oob_score=True, n_jobs=-1,
                                random_state=0)
forest.fit(train[NUMERIC], train["target"])

oob = forest.oob_decision_function_[:, 1]
score = forest.predict_proba(valid[NUMERIC])[:, 1]
auc_oob = roc_auc_score(train["target"], oob)
auc_valid = roc_auc_score(valid["target"], score)
print(f"out-of-bag AUC: {auc_oob:.3f}")
print(f"validation AUC: {auc_valid:.3f}")

votes = [a.predict_proba(cida[NUMERIC].to_numpy())[0, 1]
         for a in forest.estimators_]
print()
print(f"Ms. Cida, the forest: {np.mean(votes):.1%}")
print(f"  the trees: from {min(votes):.1%} to {max(votes):.1%}")
