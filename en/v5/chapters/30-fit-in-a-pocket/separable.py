import torch
from torch import nn

from leaf.cost import multiplications, parameters

C, S, H = 64, 128, 32                    # channels, output, side
ordinary = nn.Conv2d(C, S, 3, padding=1, bias=False)
separable = nn.Sequential(
    nn.Conv2d(C, C, 3, padding=1, groups=C, bias=False),  # dw
    nn.Conv2d(C, S, 1, bias=False))                       # pw
x = torch.randn(1, C, H, H)
for name, layer in (("ordinary 3×3", ordinary),
                    ("separable", separable)):
    p = parameters(layer)
    m = multiplications(layer, x)
    print(f"{name:10} {p:7,} parameters"
          f" {m:12,} multiplications")
print(f"ratio: {parameters(ordinary) / parameters(separable):.1f}"
      " times fewer")
