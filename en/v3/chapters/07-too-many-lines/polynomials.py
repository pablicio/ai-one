from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import (OneHotEncoder,
                                   PolynomialFeatures,
                                   StandardScaler)

from revenue_pipeline import CATEGORICAL, NUMERIC
from visits import visits


def polynomial_model(degree):
    """The regression from chapter 6, with terms up to the degree."""
    numbers = make_pipeline(
        StandardScaler(),
        PolynomialFeatures(degree, include_bias=False),
        StandardScaler())
    prepare = ColumnTransformer([
        ("numbers", numbers, NUMERIC),
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         CATEGORICAL)])
    return Pipeline([("prepare", prepare),
                     ("regression", LinearRegression())])


def three_parts():
    """Train, validation and test; the test is kept."""
    t = visits()
    X = t[NUMERIC + CATEGORICAL]
    y = t["verified_revenue"]
    X_rest, X_test, y_rest, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42)
    X_train, X_valid, y_train, y_valid = train_test_split(
        X_rest, y_rest, test_size=0.25, random_state=7)
    return X_train, X_valid, y_train, y_valid
