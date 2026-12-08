import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import roc_auc_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from purposes import labeled
from risk.data import table, train_valid
from risk.models import COLUMNS, boosting

r = labeled()
count = CountVectorizer(strip_accents="unicode")
nb = make_pipeline(count, MultinomialNB())
nb.fit(r["purpose"], r["purpose_category"])
t = table()
t["debt"] = nb.predict(t["purpose"]) == "pay debt"
columns = COLUMNS + ["debt"]

train, valid = train_valid(t)
tune = train["origination_date"] >= "2025-01-01"
before, after = train[~tune], train[tune]
model = boosting(iterations=1_500)
model.fit(before[columns], before["target"])
prepare, gb = model.named_steps.values()
X_after = prepare.transform(after[columns])
curve = [roc_auc_score(after["target"], p[:, 1])
         for p in gb.staged_predict_proba(X_after)]
best = int(np.argmax(curve)) + 1

final = boosting(iterations=best)
final.fit(train[columns], train["target"])
score = final.predict_proba(valid[columns])[:, 1]
print(f"{best} trees, AUC on validation"
      f" {roc_auc_score(valid['target'], score):.3f}")
