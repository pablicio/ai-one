from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

from visits import NUMBERS, visits

t = visits()
X, y = t[NUMBERS], t["verified_revenue"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)
for strategy in ["mean", "median"]:
    guess = DummyRegressor(strategy=strategy)
    guess.fit(X_train, y_train)
    error = mean_absolute_error(y_test, guess.predict(X_test))
    value = guess.predict(X_test[:1])[0]
    print(f"{strategy:6}  guess $ {value:8,.2f}"
          f"  error on test $ {error:,.2f}")
