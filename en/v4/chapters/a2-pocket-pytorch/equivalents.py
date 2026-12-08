"""PyTorch pieces against the same calculation in NumPy."""
import numpy as np
import torch
from torch import nn

torch.manual_seed(0)
x = torch.randn(5, 4)
y = torch.tensor([0, 2, 1, 1, 0])
X = x.numpy()


def show(name, torch_, numpy_):
    equal = np.allclose(torch_, numpy_, atol=1e-6)
    print(f"{name:28} {'equal' if equal else 'DIFFERENT'}")


layer = nn.Linear(4, 3)
W = layer.weight.detach().numpy()        # shape (3, 4)
b = layer.bias.detach().numpy()
z = layer(x)
show("nn.Linear", z.detach(), X @ W.T + b)

Z = z.detach().numpy()
p = np.exp(Z - Z.max(1, keepdims=True))
p /= p.sum(1, keepdims=True)
show("softmax", z.softmax(dim=1).detach(), p)

loss = nn.CrossEntropyLoss()(z, y)
show("nn.CrossEntropyLoss", loss.detach(),
     -np.log(p[np.arange(5), y.numpy()]).mean())

loss.backward()
G = (p - np.eye(3)[y.numpy()]) / 5        # dL/dz, ch. 8
show("backward, on W", layer.weight.grad, G.T @ X)
show("backward, on b", layer.bias.grad, G.sum(0))

norm = nn.BatchNorm1d(4)
mean, var = X.mean(0), X.var(0)
show("nn.BatchNorm1d (train)", norm(x).detach(),
     (X - mean) / np.sqrt(var + 1e-5))

optimizer = torch.optim.Adam(layer.parameters(), lr=0.01)
before = layer.weight.detach().numpy().copy()
g = layer.weight.grad.numpy()
optimizer.step()
m, s = 0.1 * g, 0.001 * g ** 2     # the first step
step = 0.01 * (m / 0.1) / (np.sqrt(s / 0.001) + 1e-8)
show("Adam, one step", layer.weight.detach(), before - step)
