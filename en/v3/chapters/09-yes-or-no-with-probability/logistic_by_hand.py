import numpy as np
from sklearn.linear_model import LogisticRegression

from risk.data import table, train_valid

FINANCIAL = ["amount", "installments", "declared_revenue",
             "burden", "previous_delinquencies",
             "age"]


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def mean_log_loss(y, p):
    """The mean cross-entropy from volume 1."""
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


train, valid = train_valid(table())
mean = train[FINANCIAL].mean()
std = train[FINANCIAL].std(ddof=0)
X = ((train[FINANCIAL] - mean) / std).to_numpy()
y = train["target"].to_numpy()

# gradient descent, as in chapter 19 of volume 1
w, b, step = np.zeros(X.shape[1]), 0.0, 1.0
for round_ in range(2_001):
    p = sigmoid(X @ w + b)
    if round_ in (0, 10, 100, 1000, 2000):
        print(f"round {round_:6,}: loss {mean_log_loss(y, p):.4f}")
    w -= step * X.T @ (p - y) / len(y)
    b -= step * np.mean(p - y)

sk = LogisticRegression(C=np.inf, tol=1e-10, max_iter=10_000)
sk.fit(X, y)
print()
print("column                   by hand  scikit-learn")
for name, a, s in zip(FINANCIAL, w, sk.coef_[0]):
    print(f"{name:22} {a:7.4f} {s:13.4f}")
print(f"{'intercept':22} {b:7.4f} {sk.intercept_[0]:13.4f}")
