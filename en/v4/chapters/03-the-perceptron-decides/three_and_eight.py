import numpy as np

from mnist import load

images, labels = load("train")
only = (labels == 3) | (labels == 8)
X = images[only].reshape(-1, 784) / 255
y = (labels[only] == 8).astype(int)

w, b = np.zeros(784), 0.0
for pass_ in range(1, 51):
    errors = 0
    for xi, yi in zip(X, y):
        predicted = 1 if xi @ w + b > 0 else 0
        if predicted != yi:
            w += (yi - predicted) * xi
            b += yi - predicted
            errors += 1
    if pass_ in (1, 2, 5, 10, 20, 30, 40, 50):
        print(f"pass {pass_:2}: {errors:4} errors")
