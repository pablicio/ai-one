"""New digits from the old ones: one pixel to the side."""
import numpy as np


def shift(X, rng):
    """Move each image up to one pixel, in each direction."""
    images = X.reshape(-1, 28, 28)
    out = np.zeros_like(images)
    steps = rng.integers(-1, 2, size=(len(X), 2))
    for k, (dy, dx) in enumerate(steps):
        out[k] = np.roll(images[k], (dy, dx), axis=(0, 1))
    return out.reshape(-1, 784)
