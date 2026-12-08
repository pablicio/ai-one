import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
net = Net([784] + [100] * 9 + [10], normalize=True)
optimizer, rng = SGD(net, 0.1), np.random.default_rng(0)
for epoch in range(3):
    one_epoch(net, optimizer, X, y, 64, rng)

# the same network, reading the digits in different ways
cases = [("evaluation, batches of 1,000", False, 1_000),
         ("evaluation, one digit at a time", False, 1),
         ("training, batches of 1,000", True, 1_000),
         ("training, batches of 8", True, 8),
         ("training, one digit at a time", True, 1)]
for name, training, batch in cases:
    net.mode(training)
    _, accuracy = evaluate(net, Xv[:2_000], yv[:2_000], batch)
    print(f"{name:32} {accuracy:7.2%}")
