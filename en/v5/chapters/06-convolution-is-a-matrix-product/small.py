import numpy as np

from leaf.convolution import correlate, im2col, toeplitz

X = np.array([[1, 2, 0],
              [0, 1, 2],
              [1, 0, 1]])
K = np.array([[1, 2],
              [3, 4]])
print("direct convolution:")
print(correlate(X, K).astype(int))

columns, shape = im2col(X[None], 2)
print("im2col: one window per column")
print(columns.astype(int))
product = K.ravel() @ columns
print("kernel as a row · columns:", product.astype(int))

T = toeplitz(K, 3)
print("Toeplitz matrix T (4 × 9):")
print(T.astype(int))
print("T · X as a row:", (T @ X.ravel()).astype(int))
