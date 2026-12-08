import numpy as np

from mnist import load


def zeros_and_ones(split):
    images, labels = load(split)
    only = (labels == 0) | (labels == 1)
    X = images[only].reshape(-1, 784) / 255
    return X, (labels[only] == 1).astype(int)    # 1 for the "one"


X, y = zeros_and_ones("train")
print(f"{len(X):,} zeros and ones in training")
w, b = np.zeros(784), 0.0
for pass_ in range(1, 51):        # at most 50 passes
    errors = 0
    for xi, yi in zip(X, y):
        predicted = 1 if xi @ w + b > 0 else 0    # the step
        if predicted != yi:          # only learns when it is wrong
            w += (yi - predicted) * xi
            b += yi - predicted
            errors += 1
    print(f"pass {pass_:2}: {errors:3} errors")
    if errors == 0:
        break

Xt, yt = zeros_and_ones("test")
accuracy = ((Xt @ w + b > 0).astype(int) == yt).mean()
print(f"\non the test set: {accuracy:.2%} of {len(Xt):,}")
np.save("pesos.npy", np.append(w, b))
