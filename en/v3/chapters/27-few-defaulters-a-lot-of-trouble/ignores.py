from sklearn.metrics import accuracy_score, recall_score

from early import split
from risk.models import COLUMNS, logistic

train, valid = split()
print(f"early in training: {train['early'].mean():.1%}"
      f" ({train['early'].sum()} of {len(train):,})")
model = logistic().fit(train[COLUMNS], train["early"])
predicted = model.predict(valid[COLUMNS])
print(f"the model flags {predicted.sum()} of {len(valid):,}")
y = valid["early"]
print(f"accuracy: {accuracy_score(y, predicted):.1%}")
print(f"recall: {recall_score(y, predicted):.0%}")
