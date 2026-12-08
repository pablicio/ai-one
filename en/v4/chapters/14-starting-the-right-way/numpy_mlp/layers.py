"""Layers that know how to go forward and back, one batch at a time."""
import numpy as np


class Linear:
    """Y = X W + b, with X of shape (batch, inputs)."""

    def __init__(self, inputs, outputs, rng, init="he"):
        scale = {"he": np.sqrt(2 / inputs),
                 "xavier": np.sqrt(1 / inputs),
                 "small": 0.01, "one": 1.0}[init]
        self.W = rng.normal(0, scale, (inputs, outputs))
        self.b = np.zeros(outputs)

    def forward(self, X):
        self.X = X                  # the backward pass will need it
        return X @ self.W + self.b

    def backward(self, dY):
        self.dW = self.X.T @ dY     # sum over the batch
        self.db = dY.sum(axis=0)
        return dY @ self.W.T        # to the previous layer

    def parameters(self):
        return [(self.W, "dW"), (self.b, "db")]


class ReLU:
    def forward(self, X):
        self.on = X > 0
        return X * self.on

    def backward(self, dY):
        return dY * self.on     # pass only where it turned on

    def parameters(self):
        return []


def softmax_entropy(Z, y):
    """The mean loss of the batch and the gradient with respect to Z."""
    Z = Z - Z.max(axis=1, keepdims=True)    # chapter 6
    log_p = Z - np.log(np.exp(Z).sum(axis=1, keepdims=True))
    n = len(y)
    loss = -log_p[np.arange(n), y].mean()
    dZ = np.exp(log_p)
    dZ[np.arange(n), y] -= 1        # softmax − label
    return loss, dZ / n


class Net:
    def __init__(self, sizes, seed=0, init="he"):
        rng = np.random.default_rng(seed)
        self.layers = []
        for a, b in zip(sizes, sizes[1:]):
            linear = Linear(a, b, rng, init)
            self.layers += [linear, ReLU()]
        self.layers.pop()          # no ReLU at the end

    def forward(self, X):
        for c in self.layers:
            X = c.forward(X)
        return X

    def backward(self, dZ):
        for c in reversed(self.layers):
            dZ = c.backward(dZ)

    def parameters(self):
        return [(c, p, g) for c in self.layers
                for p, g in c.parameters()]
