"""Neurons, layers and a network, made of Value."""
import random

from engine.value import Value


class Neuron:
    def __init__(self, inputs, activation=True):
        self.w = [Value(random.uniform(-1, 1))
                  for _ in range(inputs)]
        self.b = Value(0.0)
        self.activation = activation

    def __call__(self, x):
        terms = (wi * xi for wi, xi in zip(self.w, x))
        total = sum(terms, self.b)
        return total.tanh() if self.activation else total

    def parameters(self):
        return self.w + [self.b]


class Layer:
    def __init__(self, inputs, outputs, activation=True):
        self.neurons = [Neuron(inputs, activation)
                        for _ in range(outputs)]

    def __call__(self, x):
        return [n(x) for n in self.neurons]

    def parameters(self):
        return [p for n in self.neurons
                for p in n.parameters()]


class Net:
    """Layers in sequence; the last without activation."""

    def __init__(self, sizes):
        pairs = list(zip(sizes, sizes[1:]))
        last = len(pairs) - 1
        self.layers = [Layer(a, b, activation=i < last)
                       for i, (a, b) in enumerate(pairs)]

    def __call__(self, x):
        for c in self.layers:
            x = c(x)
        return x[0] if len(x) == 1 else x

    def parameters(self):
        return [p for c in self.layers
                for p in c.parameters()]
