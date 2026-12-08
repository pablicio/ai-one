import numpy as np

from numpy_mlp.layers import Net, softmax_entropy

rng = np.random.default_rng(1)
X = rng.normal(size=(6, 5))      # a batch of 6 examples
y = np.array([0, 2, 1, 2, 0, 1])
net = Net([5, 4, 3])
print(" ".join(type(c).__name__ for c in net.layers))


def loss():
    return softmax_entropy(net.forward(X), y)[0]


p, dZ = softmax_entropy(net.forward(X), y)
net.backward(dZ)
print(f"batch loss: {p:.6f}")

eps, worst, total = 1e-6, 0.0, 0
for layer, value, name in net.parameters():
    grad = getattr(layer, name)
    print(f"{name}: {grad.shape}, the shape of {value.shape}")
    for i in np.ndindex(value.shape):
        saved = value[i]
        value[i] = saved + eps
        plus = loss()
        value[i] = saved - eps
        minus = loss()
        value[i] = saved
        num = (plus - minus) / (2 * eps)
        larger = max(abs(grad[i]), abs(num), 1e-12)
        worst = max(worst, abs(grad[i] - num) / larger)
        total += 1
print(f"{total} parameters; largest relative difference:"
      f" {worst:.1e}")
