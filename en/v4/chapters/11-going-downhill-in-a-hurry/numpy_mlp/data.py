"""MNIST in vectors from 0 to 1, with validation split off."""
import numpy as np

from mnist import load


def mnist_vectors():
    """Train (50 thousand), validation (10 thousand) and test (10 thousand)."""
    X, y = load("train")
    Xt, yt = load("test")
    X = X.reshape(-1, 784).astype(np.float32) / 255
    Xt = Xt.reshape(-1, 784).astype(np.float32) / 255
    train = (X[:50_000], y[:50_000])
    validation = (X[50_000:], y[50_000:])
    return train, validation, (Xt, yt)
