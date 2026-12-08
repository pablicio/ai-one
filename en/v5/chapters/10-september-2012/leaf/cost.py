"""Parameters and multiplications of a network, layer by layer."""
import torch
from torch import nn


def multiplications(net, input):
    """Sum S·C·k²·H'·W' of the convolutions and n·m of the dense ones."""
    total = 0

    def count(layer, _, output):
        nonlocal total
        if isinstance(layer, nn.Conv2d):
            k = layer.weight[0].numel()   # C·k² per output
            total += output.numel() * k
        elif isinstance(layer, nn.Linear):
            total += layer.in_features * layer.out_features

    hooks = [c.register_forward_hook(count)
             for c in net.modules()
             if isinstance(c, (nn.Conv2d, nn.Linear))]
    with torch.no_grad():
        net.eval()(input)
    for g in hooks:
        g.remove()
    return total


def parameters(net):
    return sum(p.numel() for p in net.parameters())
