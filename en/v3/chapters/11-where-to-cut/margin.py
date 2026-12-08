import numpy as np

from risk.data import table, train_valid
from risk.profit import gain, profit
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
cutoffs = np.arange(0.02, 0.51, 0.01)
for margin in [0.3, 0.4, 0.5]:
    values = gain(valid, margin)
    profits = [profit(p, values, c) for c in cutoffs]
    best = cutoffs[int(np.argmax(profits))]
    print(f"margin {margin:.0%}: best cutoff {best:.2f},"
          f" approves {(p < best).mean():.0%}")
