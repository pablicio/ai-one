import time

import numpy as np

from mnist import load
from engine.net import Net as ScalarNet
from numpy_mlp.layers import Net, softmax_entropy

images, labels = load("train")
X = images.reshape(-1, 784) / 255

# the scalar engine: ten digits, a 784-30-10 network
net = ScalarNet([784, 30, 10])
start = time.perf_counter()
for x, y in zip(X[:10], labels[:10]):
    outputs = net(list(x))
    # the engine does not have cross-entropy; the sum is enough here
    loss = sum(outputs) * 1.0
    loss.backward()
per_digit = (time.perf_counter() - start) / 10
print(f"scalar engine: {per_digit * 1000:.0f} ms per digit;"
      f" one epoch: {per_digit * 60_000 / 3600:.1f} h")

# the matrix version: the whole epoch, in batches of 64
net = Net([784, 30, 10])
start = time.perf_counter()
for k in range(0, 60_000, 64):
    _, dZ = softmax_entropy(net.forward(X[k:k + 64]),
                            labels[k:k + 64])
    net.backward(dZ)
seconds = time.perf_counter() - start
print(f"NumPy in batches: one epoch in {seconds:.1f} s")
ratio = per_digit * 60_000 / seconds
print(f"ratio: about {ratio:,.0f} times")
