from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
print("minimum per leaf  leaves  AUC validation")
for minimum in [1, 50, 100, 200, 400, 800]:
    tree = DecisionTreeClassifier(min_samples_leaf=minimum,
                                  random_state=0)
    tree.fit(train[NUMERIC], train["target"])
    score = tree.predict_proba(valid[NUMERIC])[:, 1]
    auc = roc_auc_score(valid["target"], score)
    leaves = tree.get_n_leaves()
    print(f"{minimum:16} {leaves:7,} {auc:14.3f}")
