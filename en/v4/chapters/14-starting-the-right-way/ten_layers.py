import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
print("init     validation after epochs 1, 2 and 3")
for init in ["small", "xavier", "he"]:
    net = Net([784] + [100] * 9 + [10], init=init)
    optimizer = SGD(net, 0.01)
    rng = np.random.default_rng(0)
    accuracies = []
    for epoch in range(3):
        one_epoch(net, optimizer, X, y, 64, rng)
        accuracies.append(evaluate(net, Xv, yv)[1])
    line = "  ".join(f"{a:7.2%}" for a in accuracies)
    print(f"{init:8} {line}")
