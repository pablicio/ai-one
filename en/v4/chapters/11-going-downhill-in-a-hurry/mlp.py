import matplotlib.pyplot as plt
import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), (Xt, yt) = mnist_vectors()
net = Net([784, 100, 10], seed=0)
optimizer = SGD(net, rate=0.1)
rng = np.random.default_rng(0)          # the order of the batches

curve = []
print("epoch  train loss    val. loss    val. accuracy")
for epoch in range(1, 11):
    losses = one_epoch(net, optimizer, X, y, 64, rng)
    curve += losses
    pv, av = evaluate(net, Xv, yv)
    print(f"{epoch:5} {np.mean(losses):13.4f} {pv:13.4f}"
          f" {av:14.2%}")

_, at = evaluate(net, Xt, yt)
print(f"\non the test set, once only: {at:.2%}")

fig, ax = plt.subplots(figsize=(7, 3))
ax.plot(curve, lw=0.3)
ax.set_xlabel("step (one batch of 64)")
ax.set_ylabel("batch loss")
ax.set_yscale("log")
fig.tight_layout()
fig.savefig("curva_perda.png", dpi=300)
