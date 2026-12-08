import numpy as np

from leaf.convolution import convolve, correlate

X = np.array([[1, 2, 0, 1, 3],
              [0, 1, 2, 3, 1],
              [1, 0, 1, 2, 2],
              [2, 1, 0, 1, 0],
              [0, 2, 1, 0, 1]])
K = np.array([[-1, 0, 1],
              [-2, 0, 2],
              [-1, 0, 1]])
print("the first window:")
print(X[0:3, 0:3])
print("window × kernel, element by element:")
print(X[0:3, 0:3] * K)
print("sum:", (X[0:3, 0:3] * K).sum())
print("cross-correlation:")
print(correlate(X, K).astype(int))
print("convolution (flipped kernel):")
print(convolve(X, K).astype(int))
