import pandas as pd

from first_model import FINANCIAL, first_model
from risk.data import with_features, table, train_valid

train, valid = train_valid(table())
model = first_model(train)

loans = pd.read_csv("data/raw/loans.csv")
cida = with_features(loans[loans["customer_id"] == "C00000"].tail(1))
p = model.predict_proba(cida[FINANCIAL])[0, 1]
p_valid = model.predict_proba(valid[FINANCIAL])[:, 1]
above = (p_valid < p).mean()
print(f"Ms. Cida: probability of reaching 90 days: {p:.1%}")
print(f"riskier than {above:.0%} of the loans"
      " in validation")
cutoff = pd.Series(p_valid).quantile(0.90)
print(f"refusing the riskiest 10% (p > {cutoff:.1%}):"
      f" {'refuse' if p > cutoff else 'approve'}")
