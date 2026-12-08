"""Palm Credit's risk models, with the preparation attached."""
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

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
