import math

from sigmoid import sigmoid


def f1(x):
    return 3 * x ** 2 + 2 * x


def d1(x):
    return 6 * x + 2  # power, constant, and sum


def f2(x):
    return x * math.exp(x)


def d2(x):
    return math.exp(x) + x * math.exp(x)  # product rule


def f3(x):
    return math.log(x)


def d3(x):
    return 1 / x


def f4(x):
    return sigmoid(3 - 0.04 * x)


def d4(x):
    s = sigmoid(3 - 0.04 * x)
    return s * (1 - s) * (-0.04)  # chain rule


h = 1e-5
points = [0.5 * k for k in range(1, 11)]
for name, f, d in [("3x² + 2x", f1, d1), ("x e^x", f2, d2),
                   ("ln x", f3, d3), ("σ(3 − 0.04x)", f4, d4)]:
    worst = 0
    for x in points:
        numeric = (f(x + h) - f(x - h)) / (2 * h)
        worst = max(worst, abs(numeric - d(x)))
    print(f"{name:14s} largest difference: {worst:.1e}")
