from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from purposes import labeled
from risk.data import table

r = labeled()
count = CountVectorizer(strip_accents="unicode")
model = make_pipeline(count, MultinomialNB())
model.fit(r["purpose"], r["purpose_category"])

t = table()
t["predicted_purpose"] = model.predict(t["purpose"])
summary = t.groupby("predicted_purpose")["target"].agg(
    ["size", "mean"])
summary.columns = ["loans", "reached 90"]
print(summary.round(3).to_string())
