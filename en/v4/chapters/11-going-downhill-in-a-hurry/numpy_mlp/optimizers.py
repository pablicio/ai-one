"""How to take the step, after knowing the direction."""


class SGD:
    """Each parameter walks against its gradient."""

    def __init__(self, net, rate):
        self.net, self.rate = net, rate

    def step(self):
        for layer, value, name in self.net.parameters():
            value -= self.rate * getattr(layer, name)
