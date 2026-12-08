"""Palm Credit's risk models, with the preparation attached."""
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.preprocessing import StandardScaler

NUMERIC = ["amount", "installments", "declared_revenue",
           "burden", "previous_delinquencies", "age",
           "business_age_months", "customer_since_months",
           "previous_loans"]
CATEGORICAL = ["product", "business_type", "channel"]
COLUMNS = NUMERIC + CATEGORICAL


def preparation():
    return ColumnTransformer([
        ("numbers", StandardScaler(), NUMERIC),
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         CATEGORICAL)])


def logistic():
    """Logistic regression with the customer's history."""
    return Pipeline([
        ("prepare", preparation()),
        ("model", LogisticRegression(max_iter=5_000))])


def boosting(iterations=178):
    """Boosting of shallow trees; categories become codes."""
    codes = OrdinalEncoder(
        handle_unknown="use_encoded_value",
        unknown_value=np.nan)
    prepare = ColumnTransformer(
        [("categories", codes, CATEGORICAL)],
        remainder="passthrough")
    model = HistGradientBoostingClassifier(
        learning_rate=0.05, max_iter=iterations, max_depth=2,
        min_samples_leaf=50, early_stopping=False,
        categorical_features=[0, 1, 2], random_state=0)
    return Pipeline([("prepare", prepare), ("model", model)])
