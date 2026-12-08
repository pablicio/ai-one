import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

from visits import visits

COLUMNS = ["declared_revenue", "age",
           "business_age_months", "previous_loans"]
t = visits()
X_train, X_test, y_train, y_test = train_test_split(
    t[COLUMNS], t["verified_revenue"],
    test_size=0.25, random_state=42)

# by hand: a column of ones for the intercept and lstsq
A = np.column_stack([np.ones(len(X_train)), X_train])
coef, *_ = np.linalg.lstsq(A, y_train, rcond=None)

model = LinearRegression().fit(X_train, y_train)
sk = np.concatenate([[model.intercept_], model.coef_])
names = ["intercept"] + COLUMNS
print(pd.DataFrame({"by hand": coef, "scikit-learn": sk},
                   index=names).round(3).to_string())

base = DummyRegressor().fit(X_train, y_train)
for name, m in [("guess the mean", base),
                ("regression", model)]:
    error = mean_absolute_error(y_test, m.predict(X_test))
    print(f"{name:15} error on test $ {error:8,.2f}")
