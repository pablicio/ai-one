import matplotlib.pyplot as plt
import numpy as np

from jussara_rule import jussara_rules
from risk.data import table, train_valid
from risk.profit import gain, profit
from risk.models import COLUMNS, logistic

train, valid = train_valid(table())
model = logistic().fit(train[COLUMNS], train["target"])
p = model.predict_proba(valid[COLUMNS])[:, 1]
values = gain(valid)

cutoffs = np.arange(0.02, 0.51, 0.01)
profits = np.array([profit(p, values, c) for c in cutoffs])
best = cutoffs[profits.argmax()]
rule = jussara_rules(valid).all(axis=1).to_numpy()

policies = [
    ("approve everyone", values.sum(), 1.0),
    ("Jussara's rule", values[rule].sum(), rule.mean()),
    ("logistic, cutoff 0.50", profit(p, values, 0.5),
     (p < 0.5).mean()),
    (f"logistic, cutoff {best:.2f}", profits.max(),
     (p < best).mean()),
]
print("policy                         profit     approves")
for name, money, approve in policies:
    print(f"{name:26} $ {money:9,.0f} {approve:9.0%}")

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(cutoffs, profits / 1000)
ax.axvline(best, linestyle="--", color="gray")
ax.set_xlabel("cutoff: refuse above this probability")
ax.set_ylabel("profit on validation (thousand $)")
ax.set_title("The profit of each cutoff")
fig.tight_layout()
fig.savefig("lucro.png", dpi=300)
