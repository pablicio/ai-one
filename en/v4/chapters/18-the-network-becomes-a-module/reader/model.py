"""The reader's network: a PyTorch module."""
from torch import nn


class MLP(nn.Module):
    """784 pixels, hidden layers with ReLU, 10 outputs."""

    def __init__(self, hidden=(100,)):
        super().__init__()
        layers, inp = [], 784
        for n in hidden:
            layers += [nn.Linear(inp, n), nn.ReLU()]
            inp = n
        layers.append(nn.Linear(inp, 10))
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x.reshape(len(x), 784))


def count_parameters(model):
    return sum(p.numel() for p in model.parameters())
