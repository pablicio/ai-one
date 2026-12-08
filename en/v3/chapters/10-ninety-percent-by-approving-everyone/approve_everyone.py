from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
X, y = train[COLUMNS], train["target"]
Xv, yv = valid[COLUMNS], valid["target"]

everyone = DummyClassifier(strategy="most_frequent")
models = {"approve everyone": everyone,
          "logistic, cutoff 0.5": logistic()}
for name, model in models.items():
    model.fit(X, y)
    predicted = model.predict(Xv)
    matrix = confusion_matrix(yv, predicted)
    accuracy = accuracy_score(yv, predicted)
    print(f"{name} (accuracy {accuracy:.1%})")
    print("                approved  refused")
    for label, row in zip(["paid", "did not pay"], matrix):
        print(f"  {label:12} {row[0]:9,} {row[1]:9,}")
