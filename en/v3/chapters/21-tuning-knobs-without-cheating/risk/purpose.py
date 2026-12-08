"""The purpose written by the customer, as a model column."""
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from purposes import labeled


def with_debt(t):
    """Marks the applications whose purpose is to pay debt."""
    r = labeled()
    count = CountVectorizer(strip_accents="unicode")
    nb = make_pipeline(count, MultinomialNB())
    nb.fit(r["purpose"], r["purpose_category"])
    t = t.copy()
    t["debt"] = nb.predict(t["purpose"]) == "pay debt"
    return t
