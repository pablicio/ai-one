from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from risk.data import table, train_valid
from risk.models import CATEGORICAL, NUMERIC

numbers = NUMERIC + ["outstanding_balance"]
prepare = ColumnTransformer([
    ("numbers", StandardScaler(), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"),
     CATEGORICAL)])
model = Pipeline([("prepare", prepare),
                  ("model", LogisticRegression(
                      max_iter=5_000))])
train, valid = train_valid(table())
columns = numbers + CATEGORICAL
model.fit(train[columns], train["target"])
p = model.predict_proba(valid[columns])[:, 1]
auc = roc_auc_score(valid["target"], p)
print(f"with outstanding_balance: AUC {auc:.3f}")
