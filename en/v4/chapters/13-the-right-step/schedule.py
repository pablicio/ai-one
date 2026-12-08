import math

import numpy as np

from numpy_mlp.layers import Net
from numpy_mlp.data import mnist_vectors
from numpy_mlp.optimizers import Adam
from numpy_mlp.train import evaluate, one_epoch

(X, y), (Xv, yv), _ = mnist_vectors()
EPOCHS = 10


def cosine(epoch, initial=2e-3):
    """Falls from `initial` to zero in half a cosine turn."""
    turn = math.pi * epoch / EPOCHS
    return initial * 0.5 * (1 + math.cos(turn))


results = {}
for name in ["constant", "cosine"]:
    net = Net([784, 100, 10], seed=0)
    optimizer = Adam(net, 1e-3)
    rng = np.random.default_rng(0)
    for epoch in range(EPOCHS):
        if name == "cosine":
            optimizer.rate = cosine(epoch)
        one_epoch(net, optimizer, X, y, 64, rng)
    results[name] = evaluate(net, Xv, yv)

for epoch in (0, 3, 6, 9):
    rate = cosine(epoch)
    print(f"cosine, epoch {epoch + 1:2}: rate {rate:.1e}")
for name, (loss, accuracy) in results.items():
    print(f"{name:9}: val. loss {loss:.4f},"
          f" accuracy {accuracy:.2%}")
