from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import (GroupShuffleSplit,
                                     train_test_split)
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from purposes import labeled

t = labeled()
sentence, y = t["purpose"], t["purpose_category"]


def hit(train, test):
    count = CountVectorizer(strip_accents="unicode")
    model = make_pipeline(count, MultinomialNB())
    model.fit(sentence.iloc[train], y.iloc[train])
    predicted = model.predict(sentence.iloc[test])
    return (predicted == y.iloc[test]).mean()


rows = range(len(t))
train, test = train_test_split(list(rows), test_size=0.3,
                               random_state=0)
print(f"shuffling applications:   {hit(train, test):.1%}")
groups = sentence.str.lower()
split = GroupShuffleSplit(n_splits=1, test_size=0.3,
                          random_state=0)
train, test = next(split.split(t, groups=groups))
new = groups.iloc[test].nunique()
print(f"only never-seen sentences: {hit(train, test):.1%}"
      f"  ({new} sentences)")
