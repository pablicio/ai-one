from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
y = valid["target"].to_numpy()
for name, approve in [("approve everyone", p < 1.1),
                      ("cutoff 0.16", p < 0.16)]:
    rate = y[approve].mean()
    print(f"{name:18} reach 90 days: {rate:.1%}")
