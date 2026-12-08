"""How to take the step, after knowing the direction."""
import numpy as np


class SGD:
    """Each parameter walks against its gradient."""

    def __init__(self, net, rate):
        self.net, self.rate = net, rate

    def step(self):
        for layer, value, name in self.net.parameters():
            value -= self.rate * getattr(layer, name)


class Momentum(SGD):
    """The step remembers the direction of the previous steps."""

    def __init__(self, net, rate, beta=0.9):
        super().__init__(net, rate)
        self.beta, self.v = beta, {}

    def step(self):
        for layer, value, name in self.net.parameters():
            g = getattr(layer, name)
            v = self.v.get(id(value), np.zeros_like(value))
            v = self.beta * v + g
            self.v[id(value)] = v
            value -= self.rate * v


class Adam(SGD):
    """Momentum, and a step measured by the size of the gradient."""

    def __init__(self, net, rate=1e-3, b1=0.9, b2=0.999,
                 eps=1e-8):
        super().__init__(net, rate)
        self.b1, self.b2, self.eps = b1, b2, eps
        self.m, self.s, self.t = {}, {}, 0

    def step(self):
        self.t += 1
        for layer, value, name in self.net.parameters():
            g = getattr(layer, name)
            k = id(value)
            m = self.b1 * self.m.get(k, 0) + (1 - self.b1) * g
            s = (self.b2 * self.s.get(k, 0)
                 + (1 - self.b2) * g * g)
            self.m[k], self.s[k] = m, s
            m_hat = m / (1 - self.b1 ** self.t)     # startup
            s_hat = s / (1 - self.b2 ** self.t)     # correction
            step = m_hat / (np.sqrt(s_hat) + self.eps)
            value -= self.rate * step
