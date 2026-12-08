import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

from visits import NUMBERS, visits

t = visits()
X, y = t[NUMBERS], t["verified_revenue"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)
print(f"train: {len(X_train):,}   test: {len(X_test):,}")

# the baseline: guess the training mean for everyone
mean = y_train.mean()
error_train = np.abs(y_train - mean).mean()
error_test = np.abs(y_test - mean).mean()
print(f"training mean: $ {mean:,.2f}")
print(f"error guessing the mean, train: $ {error_train:,.2f}")
print(f"error guessing the mean, test:  $ {error_test:,.2f}")

icaro = HistGradientBoostingRegressor(
    max_iter=500, learning_rate=0.3, max_leaf_nodes=None,
    max_depth=None, min_samples_leaf=1, early_stopping=False,
    random_state=0)
models = {"guess the mean": DummyRegressor(),
          "Ícaro's model": icaro}
print()
print("model                  error on train  error on test")
for name, model in models.items():
    model.fit(X_train, y_train)
    on_train = mean_absolute_error(y_train,
                                   model.predict(X_train))
    on_test = mean_absolute_error(y_test,
                                  model.predict(X_test))
    print(f"{name:22} {on_train:14,.2f} {on_test:14,.2f}")
