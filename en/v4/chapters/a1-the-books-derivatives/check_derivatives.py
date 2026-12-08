"""Each derivative in the book against the numerical derivative."""
import numpy as np

rng = np.random.default_rng(4)


def numeric(f, x, h=1e-6):
    """The gradient of f, a number, by differences."""
    g = np.zeros_like(x)
    for i in np.ndindex(x.shape):
        stored = x[i]
        x[i] = stored + h
        plus = f(x)
        x[i] = stored - h
        minus = f(x)
        x[i] = stored
        g[i] = (plus - minus) / (2 * h)
    return g


def check(name, f, analytic, x):
    error = np.abs(numeric(f, x) - analytic).max()
    print(f"{name:30} {error:9.1e}")


x = rng.normal(size=(4, 5))
G = rng.normal(size=(4, 5))     # dL/doutput, drawn
sig = lambda z: 1 / (1 + np.exp(-z))
check("sigmoid", lambda z: (sig(z) * G).sum(),
      sig(x) * (1 - sig(x)) * G, x)
check("tanh", lambda z: (np.tanh(z) * G).sum(),
      (1 - np.tanh(x) ** 2) * G, x)
check("ReLU", lambda z: (np.maximum(0, z) * G).sum(),
      (x > 0) * G, x)

y = np.array([3, 0, 4, 1])           # the right classes


def entropy(z):
    z = z - z.max(axis=1, keepdims=True)
    logp = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
    return -logp[np.arange(len(y)), y].mean()


p = np.exp(x) / np.exp(x).sum(axis=1, keepdims=True)
check("softmax + cross-entropy", entropy,
      (p - np.eye(5)[y]) / len(y), x)

w, b, xs = 0.7, -0.2, 1.5
check("squared error, in w", lambda w: ((w * xs + b) ** 2),
      2 * (w * xs + b) * xs, np.array(w))

W = rng.normal(size=(5, 3))
bias = rng.normal(size=3)
Gy = rng.normal(size=(4, 3))
check("linear layer, in W", lambda W: ((x @ W + bias) * Gy)
      .sum(), x.T @ Gy, W)
check("linear layer, in b", lambda b: ((x @ W + b) * Gy)
      .sum(), Gy.sum(axis=0), bias)
check("linear layer, in X", lambda X: ((X @ W + bias) * Gy)
      .sum(), Gy @ W.T, x)


def normalize(z, axis):
    mean = z.mean(axis=axis, keepdims=True)
    std = np.sqrt(z.var(axis=axis, keepdims=True) + 1e-5)
    return (z - mean) / std, std


for name, axis in [("batch normalization", 0),
                   ("layer normalization", 1)]:
    xh, std = normalize(x, axis)
    m = lambda a: a.mean(axis=axis, keepdims=True)
    check(name, lambda z: (normalize(z, axis)[0] * G).sum(),
          (G - m(G) - xh * m(G * xh)) / std, x)

mask = rng.random(x.shape) > 0.2
check("dropout (p = 0.2)",
      lambda z: (z * mask / 0.8 * G).sum(),
      mask / 0.8 * G, x)
lam = 0.01
check("L2, in W", lambda W: lam / 2 * (W ** 2).sum(),
      lam * W, W)
