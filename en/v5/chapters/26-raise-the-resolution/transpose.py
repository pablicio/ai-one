import numpy as np
import torch
from torch.nn import functional as F

from leaf.transpose import transpose_size, toeplitz_stride

kernel = np.array([[1.0, 2, 0], [0, 1, -1], [3, 0, 1]])
w = torch.tensor(kernel)[None, None]
n, stride = 5, 2
T = toeplitz_stride(kernel, n, stride)
print("T:", T.shape, "— the convolution takes 5 × 5 to 2 × 2")

x = np.arange(25.0).reshape(5, 5)
forward = (T @ x.ravel()).reshape(2, 2)
ready = F.conv2d(torch.tensor(x)[None, None], w, stride=stride)
print("forward by the matrix equals conv2d:",
      np.allclose(forward, ready[0, 0].numpy()))

z = np.array([[1.0, 2], [3, 4]])
backward = (T.T @ z.ravel()).reshape(5, 5)
transposed = F.conv_transpose2d(torch.tensor(z)[None, None], w,
                               stride=stride)
print("backward by the transpose:")
print(backward)
print("equals conv_transpose2d:",
      np.allclose(backward, transposed[0, 0].numpy()))
print("output side by the formula:",
      transpose_size(2, 3, 2))
