import numpy as np
from sklearn.tree import DecisionTreeClassifier

from risk.target import portfolio
from risk.data import with_features, table, train_valid
from risk.models import NUMERIC

train, _ = train_valid(table())
e = portfolio()
cida = with_features(e[e["customer_id"] == "C00000"].tail(1))

rng = np.random.default_rng(0)
for i in range(8):
    # a sample of training of the same size, with replacement
    rows = rng.choice(len(train), size=len(train))
    sample = train.iloc[rows]
    tree = DecisionTreeClassifier(min_samples_leaf=200,
                                  random_state=0)
    tree.fit(sample[NUMERIC], sample["target"])
    risk = tree.predict_proba(cida[NUMERIC])[0, 1]
    print(f"tree {i + 1}: {risk:5.1%}")
