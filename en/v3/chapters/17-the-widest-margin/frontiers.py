from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from risk.data import table, train_valid

TWO = ["age", "burden"]
train, valid = train_valid(table())
sample = train.sample(3000, random_state=0)
models = {
    "logistic": LogisticRegression(),
    "linear SVM": SVC(kernel="linear",
                      class_weight="balanced"),
    "RBF SVM, gamma 0.1": SVC(kernel="rbf", gamma=0.1,
                             class_weight="balanced"),
    "RBF SVM, gamma 2": SVC(kernel="rbf", gamma=2,
                           class_weight="balanced"),
}
print("model              AUC  support vectors")
for name, svm in models.items():
    model = make_pipeline(StandardScaler(), svm)
    model.fit(sample[TWO], sample["target"])
    score = model.decision_function(valid[TWO])
    auc = roc_auc_score(valid["target"], score)
    vectors = getattr(svm, "n_support_", None)
    text = "" if vectors is None else f"{vectors.sum():,}"
    print(f"{name:18} {auc:.3f} {text:>19}")
