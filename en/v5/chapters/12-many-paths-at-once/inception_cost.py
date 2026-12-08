import torch

from leaf.cost import multiplications, parameters
from leaf.networks import Inception

# GoogLeNet's "3a" block: 192 channels of 28 × 28 at the input
x = torch.zeros(1, 192, 28, 28)
print(f"{'':14} {'parameters':>11} {'multiplications':>16}"
      f" {'output':>16}")
versions = [("no bottleneck", False), ("bottleneck", True)]
for name, bottleneck in versions:
    block = Inception(192, 64, 96, 128, 16, 32, 32, bottleneck)
    output = tuple(block(x).shape[1:])
    print(f"{name:14} {parameters(block):11,}"
          f" {multiplications(block, x):15,} {str(output):>16}")
