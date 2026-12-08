"""Convolution written by hand, in NumPy."""
from itertools import product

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


def im2col(x, k, stride=1, pad=0):
    """Each window of x (C, H, W) becomes a column."""
    x = np.pad(x, ((0, 0), (pad, pad),
                   (pad, pad)))
    C = x.shape[0]
    height = output_size(x.shape[1], k, stride)
    width = output_size(x.shape[2], k, stride)
    columns = np.zeros((C * k * k, height * width))
    for i in range(height):
        for j in range(width):
            row, col = i * stride, j * stride
            window = x[:, row:row + k, col:col + k]
            columns[:, i * width + j] = window.ravel()
    return columns, (height, width)


def conv2d_matrix(x, w, b, stride=1, pad=0):
    """The same conv2d, as a matrix product."""
    S, C, k, _ = w.shape
    columns, (height, width) = im2col(x, k, stride, pad)
    y = w.reshape(S, C * k * k) @ columns + b[:, None]
    return y.reshape(S, height, width)


def toeplitz(kernel, n):
    """The matrix T that does y = T · x on an n × n image."""
    k = kernel.shape[0]
    m = output_size(n, k)
    T = np.zeros((m * m, n * n))
    positions = product(range(m), repeat=2)       # output
    for row, (i, j) in enumerate(positions):
        for a, b in product(range(k), repeat=2):    # kernel
            T[row, (i + a) * n + (j + b)] = kernel[a, b]
    return T


def gradients(x, k, g):
    """dL/dk and dL/dx of Y = correlate(x, k); g = dL/dY."""
    d_kernel = correlate(x, g)       # x passed through g
    border = k.shape[0] - 1
    g_full = np.pad(g, border)          # frame of zeros
    d_input = correlate(g_full, k[::-1, ::-1])
    return d_kernel, d_input
