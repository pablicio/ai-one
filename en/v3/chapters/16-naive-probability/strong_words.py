import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

from purposes import labeled

t = labeled()
count = CountVectorizer(strip_accents="unicode")
X = count.fit_transform(t["purpose"])
nb = MultinomialNB().fit(X, t["purpose_category"])
vocabulary = count.get_feature_names_out()
for cls, logp in zip(nb.classes_, nb.feature_log_prob_):
    strong = vocabulary[np.argsort(-logp)[:4]]
    print(f"{cls:16} {', '.join(strong)}")
