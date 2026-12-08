import time

import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import SGD
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
print("  batch  steps  val. accuracy after one epoch")
for batch in [8, 64, 512, 50_000]:
    net = Net([784, 100, 10], seed=0)
    one_epoch(net, SGD(net, 0.1), X, y, batch,
              np.random.default_rng(0))
    _, av = evaluate(net, Xv, yv)
    steps = -(-len(X) // batch)            # ceiling division
    print(f"{batch:6,} {steps:7,} {av:14.2%}")
