from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

from visits import NUMBERS, visits

t = visits()
X, y = t[NUMBERS], t["verified_revenue"]
for seed in [1, 2, 3, 4, 5]:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=seed)
    guess = DummyRegressor().fit(X_train, y_train)
    error = mean_absolute_error(y_test, guess.predict(X_test))
    print(f"seed {seed}: error on test $ {error:,.2f}")
