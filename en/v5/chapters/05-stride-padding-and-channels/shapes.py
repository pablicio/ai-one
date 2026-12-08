import torch
from torch import nn

from leaf.convolution import output_size

layers = [nn.Conv2d(3, 16, 5),
          nn.Conv2d(16, 32, 5, stride=2),
          nn.Conv2d(32, 32, 3, stride=2, padding=1)]

print(f"{'layer':30} {'by hand':>12} {'PyTorch':>15}")
x = torch.zeros(1, 3, 128, 128)
n = 128
for c in layers:
    k, s, p = c.kernel_size[0], c.stride[0], c.padding[0]
    n = output_size(n, k, s, p)
    x = c(x)
    name = f"conv {k}×{k}, stride {s}, pad {p}"
    hand = f"{c.out_channels}×{n}×{n}"
    print(f"{name:30} {hand:>12} {str(tuple(x.shape[1:])):>15}")
print("flattened:", x.flatten(1).shape[1], "numbers")
