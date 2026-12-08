import torch
from torch import nn
from torchvision import models

from leaf.cost import multiplications, parameters
from leaf.networks import lenet

NETS = [("LeNet-5", 1998, lenet(), 32, 1),
        ("AlexNet", 2012, models.alexnet(), 224, 3),
        ("VGG-16", 2014, models.vgg16(), 224, 3),
        ("ResNet-18", 2015, models.resnet18(), 224, 3)]
print(f"{'network':10} {'year':>4} {'input':>8}"
      f" {'parameters':>12} {'multiplications':>15}")
for name, year, net, side, channels in NETS:
    x = torch.zeros(1, channels, side, side)
    mult = multiplications(net, x)
    print(f"{name:10} {year:4} {side:>5}×{side:<3}"
          f" {parameters(net):12,} {mult:15,}")

print()
print("AlexNet's convolutional layers:")
x = torch.zeros(1, 3, 224, 224)
for layer in models.alexnet().features:
    x = layer(x)
    if isinstance(layer, (nn.Conv2d, nn.MaxPool2d)):
        k = layer.kernel_size
        k = k[0] if isinstance(k, tuple) else k
        s = layer.stride
        s = s[0] if isinstance(s, tuple) else s
        kind = type(layer).__name__
        print(f"  {kind:10} {k:2}×{k:<2} stride {s}"
              f"  →  {tuple(x.shape[1:])}")
