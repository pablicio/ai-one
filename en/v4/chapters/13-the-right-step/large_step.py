import numpy as np

from numpy_mlp.layers import Net, softmax_entropy
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam
from numpy_mlp.train import evaluate

(X, y), (Xv, yv), _ = mnist_vectors()
net = Net([784, 100, 10], seed=0)
optimizer = Adam(net, rate=1.0)            # the copied rate
order = np.random.default_rng(0).permutation(len(X))
for step, k in enumerate(range(0, len(X), 64), start=1):
    i = order[k:k + 64]
    loss, dZ = softmax_entropy(net.forward(X[i]), y[i])
    net.backward(dZ)
    optimizer.step()
    if step in (1, 2, 3, 5, 10, 100, 782):
        print(f"step {step:3}: batch loss {loss:9.2f}")

_, accuracy = evaluate(net, Xv, yv)
first = net.layers[0]
hidden = np.maximum(0, Xv @ first.W + first.b)
dead = (hidden.max(axis=0) == 0).sum()
print(f"\nvalidation accuracy: {accuracy:.2%}")
print(f"hidden neurons that never turn on: {dead} of 100")
