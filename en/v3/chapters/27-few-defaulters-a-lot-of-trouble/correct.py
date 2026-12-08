from early import split
from risk.models import COLUMNS, logistic

train, valid = split()
model = logistic()
model.set_params(model__class_weight="balanced")
model.fit(train[COLUMNS], train["early"])
p = model.predict_proba(valid[COLUMNS])[:, 1]

# the weight multiplied the odds by negatives/positives; undo
pos = train["early"].sum()
neg = len(train) - pos
odds = p / (1 - p) * pos / neg
corrected = odds / (1 + odds)
print(f"true on validation:  {valid['early'].mean():.1%}")
print(f"mean with the weight: {p.mean():.1%}")
print(f"corrected mean:       {corrected.mean():.1%}")
