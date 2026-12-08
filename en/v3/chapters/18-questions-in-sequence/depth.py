from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
print("depth         leaves  AUC train  AUC validation")
for d in [1, 2, 3, 4, 5, 6, 8, 10, 15, None]:
    tree = DecisionTreeClassifier(max_depth=d,
                                  random_state=0)
    tree.fit(train[NUMERIC], train["target"])
    auc = []
    for t in [train, valid]:
        score = tree.predict_proba(t[NUMERIC])[:, 1]
        auc.append(roc_auc_score(t["target"], score))
    name = str(d or "no limit")
    print(f"{name:>12} {tree.get_n_leaves():7,}"
          f" {auc[0]:11.3f} {auc[1]:14.3f}")
