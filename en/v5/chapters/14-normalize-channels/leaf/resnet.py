"""The small ResNet, now with batch normalization."""
import torch
from torch import nn


def conv(input, output, kernel, stride, normalize):
    """Convolution and normalization; without it, the conv has bias."""
    layer = nn.Conv2d(input, output, kernel, stride,
                      kernel // 2, bias=not normalize)
    if normalize:
        return nn.Sequential(layer, nn.BatchNorm2d(output))
    return nn.Sequential(layer, nn.Identity())


class Block(nn.Module):
    """The residual block, with or without normalization."""

    def __init__(self, input, output, stride=1,
                 normalize=True):
        super().__init__()
        self.c1 = conv(input, output, 3, stride, normalize)
        self.c2 = conv(output, output, 3, 1, normalize)
        if input == output and stride == 1:
            self.shortcut = nn.Identity()
        else:                       # changes channels and resolution
            self.shortcut = conv(input, output, 1, stride,
                                 normalize)
        last = self.c2[1] if normalize else self.c2[0]
        nn.init.zeros_(last.weight)   # born as identity
        nn.init.zeros_(last.bias)

    def forward(self, x):
        f = self.c2(torch.relu(self.c1(x)))
        return torch.relu(f + self.shortcut(x))


def small_resnet(blocks=3, normalize=True):
    """The network from chapter 13, with optional normalization."""
    layers = [conv(3, 16, 3, 2, normalize), nn.ReLU()]
    channels = 16
    for stage, width in enumerate((16, 32, 64)):
        for b in range(blocks):
            stride = 2 if b == 0 and stage > 0 else 1
            block = Block(channels, width, stride, normalize)
            layers.append(block)
            channels = width
    return nn.Sequential(*layers, nn.AdaptiveAvgPool2d(1),
                         nn.Flatten(), nn.Linear(channels, 6))
