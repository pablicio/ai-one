import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
print("network               rate  validation, epochs 1 to 3")
for normalize in (False, True):
    for rate in (0.01, 0.1):
        net = Net([784] + [100] * 9 + [10],
                  normalize=normalize)
        optimizer = SGD(net, rate)
        rng = np.random.default_rng(0)
        accuracies = []
        for epoch in range(3):
            net.mode(training=True)
            one_epoch(net, optimizer, X, y, 64, rng)
            net.mode(training=False)
            accuracies.append(evaluate(net, Xv, yv)[1])
        name = "with" if normalize else "without"
        line = "  ".join(f"{a:7.2%}" for a in accuracies)
        print(f"{name} normalization     {rate:5} {line}")
