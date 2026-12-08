"""The mini-batch training loop, and evaluation."""
import numpy as np

from numpy_mlp.layers import softmax_entropy


def evaluate(net, X, y, batch=1_000):
    """The mean loss and the accuracy, without touching anything."""
    losses, hits = [], 0
    for k in range(0, len(X), batch):
        Z = net.forward(X[k:k + batch])
        p, _ = softmax_entropy(Z, y[k:k + batch])
        losses.append(p * len(Z))
        hits += (Z.argmax(axis=1) == y[k:k + batch]).sum()
    return sum(losses) / len(X), hits / len(X)


def one_epoch(net, optimizer, X, y, batch, rng,
              augment=None):
    """One pass through training, in shuffled batches."""
    order = rng.permutation(len(X))
    losses = []
    for k in range(0, len(X), batch):
        i = order[k:k + batch]
        Xl = X[i] if augment is None else augment(X[i])
        p, dZ = softmax_entropy(net.forward(Xl), y[i])
        net.backward(dZ)
        optimizer.step()
        losses.append(p)
    return losses
