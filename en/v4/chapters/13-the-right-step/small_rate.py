import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
for rate in [1e-5, 1e-3]:
    net = Net([784, 100, 10], seed=0)
    one_epoch(net, Adam(net, rate), X, y, 64,
              np.random.default_rng(0))
    loss, accuracy = evaluate(net, Xv, yv)
    print(f"rate {rate:.0e}: loss {loss:.3f},"
          f" accuracy {accuracy:.2%}")
