import numpy as np

rng = np.random.default_rng(0)
# three linear layers: 2 -> 4 -> 4 -> 1
W1, b1 = rng.normal(size=(4, 2)), rng.normal(size=4)
W2, b2 = rng.normal(size=(4, 4)), rng.normal(size=4)
W3, b3 = rng.normal(size=(1, 4)), rng.normal(size=1)


def three_layers(x):
    return W3 @ (W2 @ (W1 @ x + b1) + b2) + b3


# the same calculation, in a single layer
W = W3 @ W2 @ W1
b = W3 @ (W2 @ b1 + b2) + b3
print("the single layer: W =", W.round(3), " b =", b.round(3))

points = rng.normal(size=(1000, 2))
diff = max(abs(three_layers(x) - (W @ x + b)).max()
           for x in points)
print(f"largest difference on a thousand points: {diff:.1e}")
