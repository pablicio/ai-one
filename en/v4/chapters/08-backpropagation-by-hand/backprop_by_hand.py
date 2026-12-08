import numpy as np

from losses import cross_entropy, softmax

rng = np.random.default_rng(0)
# 2 inputs, 3 hidden with tanh, 2 outputs with softmax
P = {"W1": rng.normal(size=(3, 2)),
     "b1": rng.normal(size=3),
     "W2": rng.normal(size=(2, 3)),
     "b2": rng.normal(size=2)}
x, y = np.array([0.5, -1.2]), 1          # one example, label 1


def loss(P):
    h = np.tanh(P["W1"] @ x + P["b1"])
    return cross_entropy(P["W2"] @ h + P["b2"], y)


# forward, storing the middle values
z1 = P["W1"] @ x + P["b1"]
h = np.tanh(z1)
z2 = P["W2"] @ h + P["b2"]
print(f"loss: {cross_entropy(z2, y):.6f}")

# backward, layer by layer
G = {}
dz2 = softmax(z2) - np.eye(2)[y]        # chapter 6
G["W2"] = np.outer(dz2, h)
G["b2"] = dz2
dh = P["W2"].T @ dz2                    # back through the weights
dz1 = dh * (1 - h**2)                   # tanh derivative
G["W1"] = np.outer(dz1, x)
G["b1"] = dz1

# the check, weight by weight
eps = 1e-6
print(f"{'parameter':10} {'analytic':>11} {'numerical':>12}"
      f" {'rel. diff.':>11}")
for name, value in P.items():
    for i in np.ndindex(value.shape):
        saved = value[i]
        value[i] = saved + eps
        plus = loss(P)
        value[i] = saved - eps
        minus = loss(P)
        value[i] = saved
        num = (plus - minus) / (2 * eps)
        a = G[name][i]
        rel = abs(a - num) / max(abs(a), abs(num))
        label = f"{name}{list(i)}"
        print(f"{label:10} {a:11.6f} {num:12.6f} {rel:11.1e}")
