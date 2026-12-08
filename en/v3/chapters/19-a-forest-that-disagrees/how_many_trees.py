from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
print("trees  column draw         AUC validation")
for columns in [None, "sqrt"]:
    for n in [1, 10, 100, 500]:
        forest = RandomForestClassifier(
            n_estimators=n, min_samples_leaf=50,
            max_features=columns, n_jobs=-1, random_state=0)
        forest.fit(train[NUMERIC], train["target"])
        score = forest.predict_proba(valid[NUMERIC])[:, 1]
        auc = roc_auc_score(valid["target"], score)
        name = "all" if columns is None else "sqrt"
        print(f"{n:7} {name:>19} {auc:14.3f}")
