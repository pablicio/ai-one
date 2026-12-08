from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from risk.data import table, train_valid

TWO = ["age", "burden"]
train, valid = train_valid(table())
sample = train.sample(3000, random_state=0)
print("    C   vectors   AUC")
for C in [0.01, 1, 100]:
    svm = SVC(kernel="rbf", gamma=0.1, C=C,
              class_weight="balanced")
    model = make_pipeline(StandardScaler(), svm)
    model.fit(sample[TWO], sample["target"])
    auc = roc_auc_score(valid["target"],
                        model.decision_function(valid[TWO]))
    print(f"{C:5} {svm.n_support_.sum():9,} {auc:5.3f}")
