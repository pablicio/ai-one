import matplotlib.pyplot as plt
import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD, Adam, Momentum
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
recipes = {"SGD, rate 0.1": lambda r: SGD(r, 0.1),
           "momentum, rate 0.01": lambda r: Momentum(r, 0.01),
           "Adam, rate 0.001": lambda r: Adam(r, 1e-3)}

fig, ax = plt.subplots(figsize=(7, 3.2))
print("optimizer           val. after 1, 2 and 3 epochs")
for name, make in recipes.items():
    net = Net([784, 100, 10], seed=0)    # the same start
    optimizer = make(net)
    rng = np.random.default_rng(0)        # the same batches
    curve, accuracies = [], []
    for epoch in range(3):
        curve += one_epoch(net, optimizer, X, y, 64, rng)
        accuracies.append(evaluate(net, Xv, yv)[1])
    mean = np.convolve(curve, np.ones(100) / 100, "valid")
    ax.plot(mean, label=name)
    line = "  ".join(f"{a:.2%}" for a in accuracies)
    print(f"{name:19} {line}")
ax.set_xlabel("step")
ax.set_ylabel("loss (mean of 100 batches)")
ax.set_yscale("log")
ax.legend()
fig.tight_layout()
fig.savefig("otimizadores.png", dpi=300)
