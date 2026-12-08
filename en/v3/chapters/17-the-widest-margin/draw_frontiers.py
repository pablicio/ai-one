import matplotlib.pyplot as plt
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from risk.data import table, train_valid

TWO = ["age", "burden"]

train, _ = train_valid(table())
sample = train.sample(3000, random_state=0)
age = np.linspace(20, 75, 200)
bur = np.linspace(0, 0.8, 200)
I, C = np.meshgrid(age, bur)
grid = np.column_stack([I.ravel(), C.ravel()])
points = sample.sample(400, random_state=1)

fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
for ax, kernel in zip(axes, ["linear", "rbf"]):
    svm = SVC(kernel=kernel, gamma=2, class_weight="balanced")
    model = make_pipeline(StandardScaler(), svm)
    model.fit(sample[TWO].to_numpy(), sample["target"])
    score = model.decision_function(grid).reshape(I.shape)
    ax.contourf(I, C, score > 0, alpha=0.25, cmap="coolwarm")
    ax.scatter(points["age"], points["burden"],
               c=points["target"], cmap="coolwarm", s=8)
    ax.set_ylim(0, 0.8)
    ax.set_title(f"kernel {kernel}")
    ax.set_xlabel("age")
axes[0].set_ylabel("declared burden")
fig.tight_layout()
fig.savefig("fronteiras.png", dpi=300)
