import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from first_model import FINANCIAL
from risk.data import with_features, table, train_valid

HISTORY = ["business_age_months", "customer_since_months",
           "previous_loans"]
train, valid = train_valid(table())
loans = pd.read_csv("data/raw/loans.csv")
cida = with_features(loans[loans["customer_id"] == "C00000"].tail(1))
groups = {"financial only": FINANCIAL,
          "with history": FINANCIAL + HISTORY}
for name, columns in groups.items():
    logistic = LogisticRegression(C=np.inf, tol=1e-10,
                                  max_iter=10_000)
    model = make_pipeline(StandardScaler(), logistic)
    model.fit(train[columns], train["target"])
    p = model.predict_proba(cida[columns])[0, 1]
    pv = model.predict_proba(valid[columns])[:, 1]
    print(f"{name:16} Ms. Cida {p:6.1%}"
          f"  (above {(pv < p).mean():.0%})")
