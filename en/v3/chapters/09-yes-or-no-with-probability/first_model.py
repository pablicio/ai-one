import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from risk.data import table, train_valid

FINANCIAL = ["amount", "installments", "declared_revenue",
             "burden", "previous_delinquencies",
             "age"]


def first_model(train):
    logistic = LogisticRegression(C=np.inf, tol=1e-10,
                                  max_iter=10_000)
    model = make_pipeline(StandardScaler(), logistic)
    return model.fit(train[FINANCIAL], train["target"])


if __name__ == "__main__":
    train, valid = train_valid(table())
    model = first_model(train)
    scale = model[0].scale_
    coef = model[-1].coef_[0]
    print("column                deviation  odds ratio")
    for name, s, b in zip(FINANCIAL, scale, coef):
        print(f"{name:21} {s:7.2f} {np.exp(b):17.2f}")
