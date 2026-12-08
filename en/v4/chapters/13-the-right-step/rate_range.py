import matplotlib.pyplot as plt
import numpy as np

from numpy_mlp.layers import Net, softmax_entropy
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam

(X, y), _, _ = mnist_vectors()
net = Net([784, 100, 10], seed=0)
optimizer = Adam(net)
order = np.random.default_rng(0).permutation(len(X))

# 400 steps, with the rate growing from 10⁻⁶ to 1 on a log scale
rates = np.logspace(-6, 0, 400)
losses = []
for rate, k in zip(rates, range(0, 400 * 64, 64)):
    optimizer.rate = rate
    i = order[k:k + 64]
    loss, dZ = softmax_entropy(net.forward(X[i]), y[i])
    net.backward(dZ)
    optimizer.step()
    losses.append(loss)

mean = np.convolve(losses, np.ones(21) / 21, "valid")
center = rates[10:-10]        # the rate in the middle of each mean
bottom = mean.argmin()
drop = np.gradient(mean, np.log10(center))[:bottom]
print(f"the loss falls fastest near"
      f" {center[drop.argmin()]:.0e}")
print(f"and is smallest near {center[bottom]:.0e};"
      f" then it rises")

fig, ax = plt.subplots(figsize=(7, 3))
ax.plot(center, mean)
ax.set_xscale("log")
ax.set_xlabel("learning rate")
ax.set_ylabel("loss (mean of 20 batches)")
ax.set_ylim(0, 3)
fig.tight_layout()
fig.savefig("faixa.png", dpi=300)
