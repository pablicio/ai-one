"""Boxes: formats, intersection over union, the ones in the set."""
import csv
from collections import defaultdict

import numpy as np
import torch
from PIL import Image

from leaf.dataset import FOLDER


def to_center(c):
    """(x0, y0, x1, y1) → (cx, cy, width, height)."""
    return torch.cat([(c[..., :2] + c[..., 2:]) / 2,
                      c[..., 2:] - c[..., :2]], dim=-1)


def to_corners(c):
    """(cx, cy, width, height) → (x0, y0, x1, y1)."""
    return torch.cat([c[..., :2] - c[..., 2:] / 2,
                      c[..., :2] + c[..., 2:] / 2], dim=-1)


def area(c):
    return (c[..., 2:] - c[..., :2]).clamp(min=0).prod(dim=-1)


def iou(a, b):
    """The N × M matrix of intersections over unions."""
    top = torch.max(a[:, None, :2], b[None, :, :2])  # N×M×2
    bot = torch.min(a[:, None, 2:], b[None, :, 2:])
    inter = (bot - top).clamp(min=0).prod(dim=-1)      # N × M
    union = area(a)[:, None] + area(b)[None, :] - inter
    return inter / union


def from_mask(photo):
    """The boxes of a photo's lesions, taken from the mask."""
    name = f"{int(photo):06d}.png"
    ids = np.array(Image.open(FOLDER / "lesions" / name))
    boxes = []
    for k in range(1, ids.max() + 1):
        ys, xs = np.nonzero(ids == k)
        if len(xs):
            boxes.append([xs.min(), ys.min(),
                          xs.max() + 1, ys.max() + 1])
    return torch.tensor(boxes, dtype=torch.float)


def from_set():
    """{photo: tensor K × 4} with the boxes from boxes.csv."""
    boxes = defaultdict(list)
    with open(FOLDER / "boxes.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            corners = ("x0", "y0", "x1", "y1")
            boxes[row["photo"]].append(
                [float(row[k]) for k in corners])
    return {photo: torch.tensor(c)
            for photo, c in boxes.items()}
