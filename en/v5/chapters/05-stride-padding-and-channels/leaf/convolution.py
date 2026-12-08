"""Convolution written by hand, in NumPy."""
import numpy as np


def correlate(x, k):
    """Slide kernel k over image x, without leaving it."""
    a, b = k.shape
    height = x.shape[0] - a + 1
    width = x.shape[1] - b + 1
    y = np.zeros((height, width))
    for i in range(height):
        for j in range(width):
            window = x[i:i + a, j:j + b]
            y[i, j] = (window * k).sum()     # dot product
    return y


def convolve(x, k):
    """The convolution of mathematics: the flipped kernel."""
    return correlate(x, k[::-1, ::-1])


def output_size(n, k, stride=1, pad=0):
    """How many positions the kernel occupies in a dimension of n."""
    return (n + 2 * pad - k) // stride + 1


def conv2d(x, w, b, stride=1, pad=0):
    """Several channels: x (C, H, W), w (S, C, k, k), b (S,)."""
    x = np.pad(x, ((0, 0), (pad, pad),
                   (pad, pad)))
    S, C, k, _ = w.shape
    height = output_size(x.shape[1], k, stride)
    width = output_size(x.shape[2], k, stride)
    y = np.zeros((S, height, width))
    for i in range(height):
        for j in range(width):
            row, col = i * stride, j * stride
            window = x[:, row:row + k, col:col + k]  # C×k×k
            # one dot product per output kernel
            y[:, i, j] = (w * window).sum(axis=(1, 2, 3)) + b
    return y
