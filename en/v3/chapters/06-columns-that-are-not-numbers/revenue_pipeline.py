from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from visits import visits

NUMERIC = ["declared_revenue", "age",
           "business_age_months", "previous_loans"]
CATEGORICAL = ["business_type", "region", "channel"]


def new_model():
    prepare = ColumnTransformer([
        ("numbers", StandardScaler(), NUMERIC),
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         CATEGORICAL),
    ])
    return Pipeline([("prepare", prepare),
                     ("regression", LinearRegression())])


if __name__ == "__main__":
    t = visits()
    X = t[NUMERIC + CATEGORICAL]
    y = t["verified_revenue"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42)
    model = new_model().fit(X_train, y_train)
    predicted = model.predict(X_test)
    error = mean_absolute_error(y_test, predicted)
    r2 = model.score(X_test, y_test)
    print(f"error on test: $ {error:,.2f}")
    print(f"R² on test:    {r2:.3f}")
    names = model["prepare"].get_feature_names_out()
    print(f"{len(names)} columns after preparation:")
    for name in names[:6]:
        print("  ", name)
    print("   ...")
