import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
net = Net([784, 100, 10], seed=0)
for c in net.layers[::2]:            # the linear layers
    c.W[:] = 0.01                      # all weights equal

one_epoch(net, Adam(net), X, y, 64, np.random.default_rng(0))
W1 = net.layers[0].W
equal = np.unique(W1.round(10), axis=1).shape[1]
print(f"hidden neurons different from one another: {equal}")
print(f"validation accuracy: {evaluate(net, Xv, yv)[1]:.2%}")
