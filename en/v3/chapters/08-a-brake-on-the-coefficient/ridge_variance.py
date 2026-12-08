import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
loans = pd.read_csv("data/raw/loans.csv")
c = pd.read_csv("data/raw/customers.csv")
cida = loans[loans["customer_id"] == "C00000"].tail(1).merge(
    c[["customer_id", "region"]], on="customer_id")
draw = np.random.default_rng(2027)
samples = [draw.choice(len(X_train), size=600,
                       replace=False) for _ in range(5)]
for name, brake in [("no brake", None), ("Ridge 100", 100)]:
    predictions = []
    for rows in samples:
        model = polynomial_model(4)
        if brake:
            model.set_params(regression=Ridge(alpha=brake))
        X, y = X_train.iloc[rows], y_train.iloc[rows]
        model.fit(X, y)
        predictions.append(model.predict(cida)[0])
    text = "  ".join(f"{p:9,.0f}" for p in predictions)
    print(f"{name:9}: {text}")
