from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from revenue_pipeline import CATEGORICAL, NUMERIC
from visits import visits

t = visits()
X_train, X_test, y_train, y_test = train_test_split(
    t[NUMERIC + CATEGORICAL], t["verified_revenue"],
    test_size=0.25, random_state=42)
for out in CATEGORICAL:
    stay = [c for c in CATEGORICAL if c != out]
    prepare = ColumnTransformer([
        ("numbers", StandardScaler(), NUMERIC),
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         stay)])
    model = Pipeline([("prepare", prepare),
                      ("regression", LinearRegression())])
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    error = mean_absolute_error(y_test, predicted)
    print(f"without {out:13} $ {error:,.2f}")
