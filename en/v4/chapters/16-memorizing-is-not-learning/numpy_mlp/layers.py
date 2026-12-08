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


class BatchNorm:
    """Normalize each neuron by the mean and deviation of the batch."""

    def __init__(self, n, momentum=0.9, eps=1e-5):
        self.gamma, self.beta = np.ones(n), np.zeros(n)
        self.mean_run, self.var_run = np.zeros(n), np.ones(n)
        self.momentum, self.eps = momentum, eps
        self.training = True

    def forward(self, X):
        if self.training:                  # the batch calculations
            mean, var = X.mean(axis=0), X.var(axis=0)
            m = self.momentum
            self.mean_run = (m * self.mean_run
                             + (1 - m) * mean)
            self.var_run = m * self.var_run + (1 - m) * var
        else:                               # the stored ones
            mean, var = self.mean_run, self.var_run
        self.std = np.sqrt(var + self.eps)
        self.Xn = (X - mean) / self.std
        return self.gamma * self.Xn + self.beta

    def backward(self, dY):
        self.dgamma = (dY * self.Xn).sum(axis=0)
        self.dbeta = dY.sum(axis=0)
        dXn = dY * self.gamma
        # the mean and the deviation also depend on each example
        center = dXn - dXn.mean(axis=0)
        spin = self.Xn * (dXn * self.Xn).mean(axis=0)
        return (center - spin) / self.std

    def parameters(self):
        return [(self.gamma, "dgamma"), (self.beta, "dbeta")]


class Dropout:
    """In training, turn off each neuron with probability p."""

    def __init__(self, p, seed=0):
        self.p, self.training = p, True
        self.rng = np.random.default_rng(seed)

    def forward(self, X):
        if not self.training:
            return X                    # at evaluation, nothing
        keep = self.rng.random(X.shape) >= self.p
        self.mask = keep / (1 - self.p)   # compensate
        return X * self.mask

    def backward(self, dY):
        return dY * self.mask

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
    def __init__(self, sizes, seed=0, init="he",
                 normalize=False, dropout=0.0):
        rng = np.random.default_rng(seed)
        self.layers = []
        for a, b in zip(sizes, sizes[1:]):
            self.layers.append(Linear(a, b, rng, init))
            if normalize:
                self.layers.append(BatchNorm(b))
            self.layers.append(ReLU())
            if dropout:
                k = seed + len(self.layers)  # a different one each
                self.layers.append(Dropout(dropout, k))
        while not isinstance(self.layers[-1], Linear):
            self.layers.pop()      # nothing after the last

    def mode(self, training):
        """Training: batch calculations; evaluation: the stored ones."""
        for c in self.layers:
            if hasattr(c, "training"):
                c.training = training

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
