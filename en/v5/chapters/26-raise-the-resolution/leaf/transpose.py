"""Convolution with stride as a matrix, and its transpose."""
from itertools import product

import numpy as np

from leaf.convolution import output_size


def toeplitz_stride(kernel, n, stride):
    """The T matrix of y = T · x for a convolution (correlation)
    with stride, no padding, on an n × n image."""
    k = kernel.shape[0]
    m = output_size(n, k, stride)
    T = np.zeros((m * m, n * n))
    out = product(range(m), repeat=2)
    for row, (i, j) in enumerate(out):
        for a, b in product(range(k), repeat=2):
            T[row, (i * stride + a) * n + (j * stride + b)] = \
                kernel[a, b]
    return T


def transpose_size(m, k, stride, pad=0, extra=0):
    """The output side of the transposed convolution."""
    return (m - 1) * stride - 2 * pad + k + extra
