"""A representation in which similar leaves sit near."""
import numpy as np
import torch
from PIL import Image
from torch import nn

from leaf.quality import tensors


class Projection(nn.Module):
    """512 features → 64 numbers of length 1."""

    def __init__(self, input=512, output=64):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(input, 256),
                                 nn.ReLU(),
                                 nn.Linear(256, output))

    def forward(self, f):
        return nn.functional.normalize(self.net(f), dim=1)


def distances(a, b):
    """The N × M matrix of squared Euclidean distances:
    |a|² + |b|² − 2 a·b, with no loop at all."""
    return ((a ** 2).sum(1)[:, None] + (b ** 2).sum(1)[None]
            - 2 * a @ b.T).clamp(min=0)


def triplet_loss(z, y):
    """For each anchor, the farthest positive and the nearest
    negative of the batch, with a soft margin (Hermans, Beyer and
    Leibe, 2017): log(1 + exp(d(a, p) − d(a, n)))."""
    d = distances(z, z).add(1e-12).sqrt()
    same = y[:, None] == y[None]
    positive = (d * same).max(dim=1).values
    negative = (d + 1e9 * same).min(dim=1).values
    return nn.functional.softplus(positive - negative).mean()


def halo_photos():
    """The 60 photos in data/halo-blight, reduced to 128 px."""
    photos = []
    for n in range(1, 61):
        img = Image.open(f"data/halo-blight/{n:02d}.jpg")
        img = img.resize((128, 128), Image.BOX)
        photos.append(np.array(img))
    return tensors(photos)
