"""Landmarks: the tip and the petiole of the leaf."""
import csv
import math

import numpy as np
import torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset
from torchvision.transforms import v2

from leaf.dataset import STD, MEAN, Leaves
from leaf.networks import pool_block

CENTER = 63.5                     # the center of the 128 photo


def rotate_points(p, degrees):
    """The points p (K × 2, in pixels) rotated as torchvision's
    rotate rotates the photo: counterclockwise, around the center."""
    a = math.radians(degrees)
    R = torch.tensor([[math.cos(a), math.sin(a)],
                      [-math.sin(a), math.cos(a)]])
    return (p - CENTER) @ R.T + CENTER


def angle(p):
    """Degrees of the petiole → tip vector; 0 is the upright leaf."""
    v = p[..., 0, :] - p[..., 1, :]
    return torch.rad2deg(torch.atan2(v[..., 0], -v[..., 1]))


class Points(Dataset):
    """Photos and points (2 × 2, in fractions of the side); with
    `rotate`, photo and points rotate together by a drawn angle."""

    def __init__(self, which, rotate=False):
        self.photos = Leaves(which)
        self.points = torch.tensor(
            [[[float(f["tip_x"]), float(f["tip_y"])],
              [float(f["petiole_x"]), float(f["petiole_y"])]]
             for f in self.photos.rows]) / 2   # 256 → 128
        self.rotate = rotate

    def __len__(self):
        return len(self.photos)

    def __getitem__(self, i):
        x, _ = self.photos[i]
        p = self.points[i]
        if self.rotate:
            degrees = (torch.rand(()) * 360 - 180).item()
            x = v2.functional.rotate(x, degrees)
            p = rotate_points(p, degrees)
        return x, p / 128


class RotatedPoints(Dataset):
    """The photos in data/rotated, with the tip and the petiole."""

    def __init__(self, which):
        with open("data/rotated/rotated.csv",
                  encoding="utf-8") as f:
            rows = [x for x in csv.DictReader(f)
                    if x["folder"] == which]
        photos = []
        for x in rows:
            name = f"{int(x['photo']):04d}.jpg"
            img = Image.open(f"data/rotated/{which}/{name}")
            img = img.resize((128, 128), Image.BOX)
            photos.append(np.array(img))
        x = torch.from_numpy(np.stack(photos))
        x = x.permute(0, 3, 1, 2)
        mean = torch.tensor(MEAN).view(3, 1, 1)
        std = torch.tensor(STD).view(3, 1, 1)
        self.x = (x.float() / 255 - mean) / std
        self.points = torch.tensor(
            [[[float(f["tip_x"]), float(f["tip_y"])],
              [float(f["petiole_x"]), float(f["petiole_y"])]]
             for f in rows]) / 2
        self.truth = [x["truth"] for x in rows]

    def __len__(self):
        return len(self.x)

    def __getitem__(self, i):
        return self.x[i], self.points[i] / 128


class Regression(nn.Module):
    """Four numbers straight from the global average."""

    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            *pool_block(3, 16), *pool_block(16, 32),
            *pool_block(32, 64), *pool_block(64, 64),
            nn.AdaptiveAvgPool2d(1), nn.Flatten(),
            nn.Linear(64, 4))

    def forward(self, x):
        return torch.sigmoid(self.net(x)).view(-1, 2, 2)


def soft_argmax(maps):
    """The expected position of each map (N × K × h × w), in
    fractions of the side: the mean of the coordinates weighted by
    the softmax of the values."""
    n, k, h, w = maps.shape
    p = maps.flatten(2).softmax(dim=2).view(n, k, h, w)
    xs = (torch.arange(w) + 0.5) / w           # centers
    ys = (torch.arange(h) + 0.5) / h
    x = (p.sum(dim=2) * xs).sum(dim=2)   # sum of the rows
    y = (p.sum(dim=3) * ys).sum(dim=2)   # and of the columns
    return torch.stack([x, y], dim=2)          # N × K × 2


class Heatmaps(nn.Module):
    """A 16 × 16 map per point, read by soft_argmax."""

    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            *pool_block(3, 16), *pool_block(16, 32),
            *pool_block(32, 64),
            nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(),
            nn.Conv2d(64, 2, 1))               # 2 × 16 × 16

    def forward(self, x):
        return soft_argmax(self.net(x))
