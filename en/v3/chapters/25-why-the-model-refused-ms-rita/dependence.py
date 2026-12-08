import matplotlib.pyplot as plt
from sklearn.inspection import partial_dependence

from risk.champion import FINAL_COLUMNS, trained
from risk.data import seal, table
from risk.purpose import with_debt

model = trained()
unlocked, _ = seal(with_debt(table()))
X = unlocked[FINAL_COLUMNS]
X = X.astype({"business_age_months": float})  # wants float

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), sharey=True)
for ax, column in zip(axes, ["burden",
                             "business_age_months"]):
    pd_ = partial_dependence(model, X, [column],
                             response_method="predict_proba")
    grid, mean = pd_["grid_values"][0], pd_["average"][0]
    ax.plot(grid, mean)
    ax.set_xlabel(column)
    print(f"{column}: from {mean.min():.1%}"
          f" to {mean.max():.1%}")
axes[0].set_ylabel("mean predicted risk")
fig.tight_layout()
fig.savefig("dependence.png", dpi=300)
