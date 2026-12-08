import matplotlib.pyplot as plt

from numpy_mlp.layers import ReLU, Net
from numpy_mlp.data import mnist_vectors

_, (Xv, _), _ = mnist_vectors()
fig, axes = plt.subplots(1, 4, figsize=(10, 2.4), sharey=True)
print("init     deviation of the output of layers 1, 3, 5, 7 and 9")
INITS = ["small", "one", "xavier", "he"]
for ax, init in zip(axes, INITS):
    net = Net([784] + [100] * 9 + [10], init=init)
    A, deviations = Xv[:1000], []
    for layer in net.layers:
        A = layer.forward(A)
        if isinstance(layer, ReLU):
            deviations.append(A.std())
    line = "  ".join(f"{d:8.1e}" for d in deviations[::2])
    print(f"{init:8} {line}")
    ax.semilogy(range(1, 10), deviations, marker="o")
    ax.set_title(init)
    ax.set_xlabel("layer")
axes[0].set_ylabel("deviation of the activations")
fig.tight_layout()
fig.savefig("sinal.png", dpi=300)
