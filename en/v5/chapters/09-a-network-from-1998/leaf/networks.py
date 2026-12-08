"""The book's networks, from the simplest to the deepest."""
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
