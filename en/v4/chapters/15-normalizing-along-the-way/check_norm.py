import numpy as np

from numpy_mlp.layers import Net, softmax_entropy

rng = np.random.default_rng(1)
X = rng.normal(size=(8, 5))
y = np.array([0, 2, 1, 2, 0, 1, 1, 0])
net = Net([5, 4, 3], normalize=True)
print(" ".join(type(c).__name__ for c in net.layers))


def loss():
    return softmax_entropy(net.forward(X), y)[0]


net.backward(softmax_entropy(net.forward(X), y)[1])
eps, worst, total = 1e-6, 0.0, 0
for layer, value, name in net.parameters():
    grad = getattr(layer, name)
    for i in np.ndindex(value.shape):
        saved = value[i]
        value[i] = saved + eps
        plus = loss()
        value[i] = saved - eps
        minus = loss()
        value[i] = saved
        num = (plus - minus) / (2 * eps)
        larger = max(abs(grad[i]), abs(num), 1e-8)
        worst = max(worst, abs(grad[i] - num) / larger)
        total += 1
print(f"{total} parameters; largest relative difference:"
      f" {worst:.1e}")
