"""The book's networks, from the simplest to the deepest."""
import torch
from torch import nn


def pool_block(input, output):
    """3×3 convolution, ReLU and 2×2 max pooling."""
    return [nn.Conv2d(input, output, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2)]


def dense_net():
    """Three blocks and a dense layer: 128 → 16 pixels."""
    return nn.Sequential(
        *pool_block(3, 16), *pool_block(16, 32),
        *pool_block(32, 64), nn.Flatten(),
        nn.Linear(64 * 16 * 16, 6))


def global_net():
    """Four blocks and the mean of each channel at the end."""
    return nn.Sequential(
        *pool_block(3, 16), *pool_block(16, 32),
        *pool_block(32, 64), *pool_block(64, 64),
        nn.AdaptiveAvgPool2d(1), nn.Flatten(),
        nn.Linear(64, 6))


def lenet(channels=1, classes=10):
    """The 1998 LeNet-5, with today's simplifications."""
    return nn.Sequential(
        nn.Conv2d(channels, 6, 5), nn.Tanh(),    # C1: 6 × 28²
        nn.AvgPool2d(2),                         # S2: 6 × 14²
        nn.Conv2d(6, 16, 5), nn.Tanh(),          # C3: 16 × 10²
        nn.AvgPool2d(2),                         # S4: 16 × 5²
        nn.Conv2d(16, 120, 5), nn.Tanh(),        # C5: 120 × 1²
        nn.Flatten(),
        nn.Linear(120, 84), nn.Tanh(),           # F6
        nn.Linear(84, classes))                  # output


def vgg(convs_per_block, widths=(16, 32, 64, 128)):
    """Blocks of 3×3 convolutions and a max pooling, VGG-style."""
    layers, channels = [], 3
    for width in widths:
        for _ in range(convs_per_block):
            conv = nn.Conv2d(channels, width, 3, padding=1)
            layers += [conv, nn.ReLU()]
            channels = width
        layers.append(nn.MaxPool2d(2))
    return nn.Sequential(*layers, nn.AdaptiveAvgPool2d(1),
                         nn.Flatten(), nn.Linear(channels, 6))


class Inception(nn.Module):
    """Four paths in parallel, joined on the channels."""

    def __init__(self, c, n1, r3, n3, r5, n5, np_,
                 bottleneck=True):
        super().__init__()

        def conv(e, s, k):
            layer = nn.Conv2d(e, s, k, padding=k // 2)
            return nn.Sequential(layer, nn.ReLU())

        self.one = conv(c, n1, 1)
        if bottleneck:   # the 1×1 reduces the channels first
            self.three = nn.Sequential(conv(c, r3, 1),
                                       conv(r3, n3, 3))
            self.five = nn.Sequential(conv(c, r5, 1),
                                      conv(r5, n5, 5))
            self.pool = nn.Sequential(nn.MaxPool2d(3, 1, 1),
                                      conv(c, np_, 1))
        else:
            self.three = conv(c, n3, 3)
            self.five = conv(c, n5, 5)
            self.pool = nn.MaxPool2d(3, 1, 1)

    def forward(self, x):
        paths = [self.one(x), self.three(x), self.five(x),
                 self.pool(x)]
        return torch.cat(paths, dim=1)


def inception_net():
    """Two entry convolutions and two Inception blocks."""
    def entry(e, s):
        return [nn.Conv2d(e, s, 3, padding=1), nn.ReLU(),
                nn.MaxPool2d(2)]
    return nn.Sequential(
        *entry(3, 16), *entry(16, 32),           # 32 × 32²
        Inception(32, 16, 16, 32, 8, 8, 8),      # 64 channels
        nn.MaxPool2d(2),
        Inception(64, 32, 32, 64, 8, 16, 16),    # 128 channels
        nn.MaxPool2d(2), nn.AdaptiveAvgPool2d(1),
        nn.Flatten(), nn.Linear(128, 6))


class Block(nn.Module):
    """Two 3×3 convolutions; with a shortcut, adds the input."""

    def __init__(self, input, output, stride=1, residual=True):
        super().__init__()
        self.c1 = nn.Conv2d(input, output, 3, stride, 1)
        self.c2 = nn.Conv2d(output, output, 3, 1, 1)
        self.residual = residual
        if input == output and stride == 1:
            self.shortcut = nn.Identity()
        else:                       # changes channels and resolution
            self.shortcut = nn.Conv2d(input, output, 1, stride)
        if residual:       # the block starts as the identity
            nn.init.zeros_(self.c2.weight)
            nn.init.zeros_(self.c2.bias)

    def forward(self, x):
        f = self.c2(torch.relu(self.c1(x)))
        if self.residual:
            return torch.relu(f + self.shortcut(x))
        return torch.relu(f)


def small_resnet(blocks=3, residual=True):
    """Entry, three stages of blocks and the global mean."""
    layers = [nn.Conv2d(3, 16, 3, 2, 1), nn.ReLU()]
    channels = 16
    for stage, width in enumerate((16, 32, 64)):
        for b in range(blocks):
            stride = 2 if b == 0 and stage > 0 else 1
            block = Block(channels, width, stride, residual)
            layers.append(block)
            channels = width
    return nn.Sequential(*layers, nn.AdaptiveAvgPool2d(1),
                         nn.Flatten(), nn.Linear(channels, 6))
