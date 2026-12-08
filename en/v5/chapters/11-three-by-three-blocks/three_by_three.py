import torch
from torch import nn

from leaf.cost import multiplications, parameters

C = 64
one = nn.Conv2d(C, C, 5, padding=2)
two = nn.Sequential(nn.Conv2d(C, C, 3, padding=1), nn.ReLU(),
                    nn.Conv2d(C, C, 3, padding=1))
x = torch.zeros(1, C, 32, 32)
for name, layer in [("one 5×5", one), ("two 3×3", two)]:
    print(f"{name:9} parameters {parameters(layer):7,}"
          f"  multiplications {multiplications(layer, x):11,}")


def reach(layer):
    """How many input columns move the center pixel."""
    x = torch.randn(1, C, 32, 32, requires_grad=True)
    layer(x)[0, :, 16, 16].sum().backward()
    columns = (x.grad.abs().sum(dim=(0, 1, 2)) > 0).nonzero()
    return columns.max().item() - columns.min().item() + 1


torch.manual_seed(0)
print("receptive field: one 5×5 →", reach(one),
      "· two 3×3 →", reach(two))
