from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from risk.models import CATEGORICAL, NUMERIC

WITH_DPD = NUMERIC + ["current_days_past_due"]


def logistic_with_dpd():
    """The logistic from chapter 10, plus the suspect column."""
    prepare = ColumnTransformer([
        ("numbers", StandardScaler(), WITH_DPD),
        ("categories", OneHotEncoder(handle_unknown="ignore"),
         CATEGORICAL)])
    logistic = LogisticRegression(max_iter=5_000)
    return Pipeline([("prepare", prepare),
                     ("model", logistic)])
