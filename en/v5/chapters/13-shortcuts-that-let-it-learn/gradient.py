import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.networks import small_resnet

x, y = next(iter(torch.utils.data.DataLoader(Leaves("train"),
                                             batch_size=64)))
for name, residual in [("plain", False), ("residual", True)]:
    torch.manual_seed(0)
    net = small_resnet(3, residual)
    nn.CrossEntropyLoss()(net(x), y).backward()
    first = net[0].weight.grad.norm().item()
    last = net[-1].weight.grad.norm().item()
    print(f"{name:9} gradient at the first {first:.2e},"
          f" at the last {last:.2e}")
