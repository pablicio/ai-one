import numpy as np
import pandas as pd

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
loans = pd.read_csv("data/raw/loans.csv")
c = pd.read_csv("data/raw/customers.csv")
cida = loans[loans["customer_id"] == "C00000"].tail(1).merge(
    c[["customer_id", "region"]], on="customer_id")
draw = np.random.default_rng(2027)
for degree in [1, 6]:
    predictions = []
    for _ in range(5):
        rows = draw.choice(len(X_train), size=600,
                           replace=False)
        model = polynomial_model(degree).fit(
            X_train.iloc[rows], y_train.iloc[rows])
        predictions.append(model.predict(cida)[0])
    text = "  ".join(f"{p:8,.0f}" for p in predictions)
    print(f"degree {degree}: {text}")
