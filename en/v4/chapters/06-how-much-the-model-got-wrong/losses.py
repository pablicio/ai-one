"""Softmax and losses, the way that does not overflow."""
import numpy as np


def log_softmax(z):
    """log of softmax, by the log-sum-exp calculation."""
    m = z.max(axis=-1, keepdims=True)
    lse = m + np.log(np.exp(z - m).sum(axis=-1, keepdims=True))
    return z - lse


def softmax(z):
    return np.exp(log_softmax(z))


def cross_entropy(z, label):
    """−log of the probability the network gives the right label."""
    return -log_softmax(z)[..., label]


def squared(z, label):
    """Squared distance to the label."""
    target = np.zeros(z.shape[-1])
    target[label] = 1
    return ((softmax(z) - target) ** 2).sum(axis=-1)
