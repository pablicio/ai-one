from risk.data import table, train_valid
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
yv = valid["target"].to_numpy()
print("cutoff  refuse  precision  recall")
for cutoff in [0.5, 0.3, 0.2, 0.15, 0.1]:
    refuse = p >= cutoff
    precision = yv[refuse].mean()
    recall = refuse[yv == 1].mean()
    print(f"{cutoff:5.2f} {refuse.mean():7.1%} {precision:9.1%}"
          f" {recall:10.1%}")
