import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.networks import global_net

net = global_net()
field, jump = 1, 1          # in pixels of the photo
print(f"{'layer':12} {'field':>6} {'jump':>6}")
for layer in net:
    if isinstance(layer, (nn.Conv2d, nn.MaxPool2d)):
        k = layer.kernel_size
        k = k[0] if isinstance(k, tuple) else k
        s = layer.stride
        s = s[0] if isinstance(s, tuple) else s
        field += (k - 1) * jump
        jump *= s
        name = type(layer).__name__
        print(f"{name:12} {field:6} {jump:6}")


def reach(model, x):
    """How many rows of the photo move the pixel (4, 4) at the end."""
    x = x.clone().requires_grad_(True)
    maps = model[:-3](x)              # before the global mean
    maps[0, :, 4, 4].sum().backward()
    rows = (x.grad.abs().sum(dim=(0, 1, 3)) > 0).nonzero()
    return rows.max().item() - rows.min().item() + 1


photo = Leaves("validation")[0][0][None]
print("rows of the photo that move pixel (4, 4) at the end:",
      reach(net, photo))
