from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import roc_auc_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from purposes import labeled
from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

r = labeled()
count = CountVectorizer(strip_accents="unicode")
nb = make_pipeline(count, MultinomialNB())
nb.fit(r["purpose"], r["purpose_category"])
t = table()
t["with_debt"] = (nb.predict(t["purpose"]) == "pay debt")
train, valid = train_valid(t)
groups = {"without purpose": COLUMNS,
          "with 'pay debt'": COLUMNS + ["with_debt"]}
for name, columns in groups.items():
    model = logistic()
    if "with_debt" in columns:
        model.set_params(prepare__remainder="passthrough")
    model.fit(train[columns], train["target"])
    p = model.predict_proba(valid[columns])[:, 1]
    auc = roc_auc_score(valid["target"], p)
    print(f"{name:19} AUC {auc:.3f}")
