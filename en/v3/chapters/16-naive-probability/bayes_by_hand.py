import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

from purposes import labeled

t = labeled()
words = CountVectorizer(strip_accents="unicode")
X = words.fit_transform(t["purpose"]).toarray()
y = t["purpose_category"].to_numpy()
classes = np.unique(y)
print(f"{len(t)} sentences, {X.shape[1]} different words")

# by hand: each class's prior and the counts with Laplace
log_prior = np.log([np.mean(y == c) for c in classes])
count = np.array([X[y == c].sum(axis=0) for c in classes])
smooth = count + 1                       # Laplace: add 1
log_word = np.log(smooth / smooth.sum(axis=1, keepdims=True))


def by_hand(sentences):
    x = words.transform(sentences).toarray()
    log_post = x @ log_word.T + log_prior
    log_post -= log_post.max(axis=1, keepdims=True)
    p = np.exp(log_post)
    return p / p.sum(axis=1, keepdims=True)


nb = MultinomialNB(alpha=1.0).fit(X, y)
new = ["to keep the business going", "SETTLE WITH THE LOAN SHARK",
       "buy fabric and pay off a bill"]
print("classes:", ", ".join(c.split()[-1] for c in classes))
by_sklearn = nb.predict_proba(words.transform(new))
for sentence, m, s in zip(new, by_hand(new), by_sklearn):
    print(f"{sentence}")
    print("  by hand: ", " ".join(f"{v:.3f}" for v in m))
    print("  sklearn: ", " ".join(f"{v:.3f}" for v in s))
