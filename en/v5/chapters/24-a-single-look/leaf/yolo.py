"""A one-stage detector in the YOLO style, from scratch."""
import csv
from collections import defaultdict

import torch
from torch import nn
from torch.utils.data import Dataset

from leaf.dataset import FOLDER, Leaves
from leaf.detection import nms

TYPES = ["rust", "cercospora", "leaf-miner", "phoma",
         "sunscald"]
S, CELL = 16, 16           # 16 × 16 grid on the 256 photo


def boxes_with_type():
    """{photo: tensor K × 5}: corners and the type number."""
    boxes = defaultdict(list)
    with open(FOLDER / "boxes.csv", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            corners = [float(x[k]) for k in ("x0", "y0", "x1",
                                             "y1")]
            kind = TYPES.index(x["type"])
            boxes[x["photo"]].append(corners + [kind])
    return {photo: torch.tensor(c)
            for photo, c in boxes.items()}


def shape_iou(wh, centers):
    """IoU between same-center shapes (width, height):
    the N × K matrix."""
    inter = torch.min(wh[:, None], centers[None]).prod(dim=2)
    union = (wh.prod(dim=1)[:, None] + centers.prod(dim=1)
             - inter)
    return inter / union


def kmeans(wh, k, steps=50, seed=0):
    """Anchors: k-means of the shapes with distance 1 − IoU."""
    rng = torch.Generator().manual_seed(seed)
    order = torch.randperm(len(wh), generator=rng)
    centers = wh[order[:k]].clone()
    for _ in range(steps):
        group = (1 - shape_iou(wh, centers)).argmin(dim=1)
        new = []
        for j in range(k):     # empty group: stays where it is
            members = wh[group == j]
            new.append(members.median(dim=0).values
                       if len(members) else centers[j])
        centers = torch.stack(new)
    return centers[centers.prod(dim=1).argsort()]


class Grid(Dataset):
    """256 photos and the target of each anchor of each cell:
    object, tx, ty, tw, th and the type (−1 where there is no lesion)."""

    def __init__(self, which, anchors):
        self.photos = Leaves(which, side=256)
        all_of_them = boxes_with_type()
        self.boxes, self.targets = [], []
        for row in self.photos.rows:
            c = all_of_them.get(row["photo"], torch.zeros(0, 5))
            target = torch.zeros(len(anchors), 6, S, S)
            target[:, 5] = -1
            for x0, y0, x1, y1, kind in c.tolist():
                cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, \
                    x1 - x0, y1 - y0
                j, i = int(cx // CELL), int(cy // CELL)
                shape = torch.tensor([[w, h]])
                a = shape_iou(shape, anchors)[0].argmax()
                target[a, :, i, j] = torch.tensor([
                    1.0, cx / CELL - j, cy / CELL - i,
                    torch.log(w / anchors[a, 0]).item(),
                    torch.log(h / anchors[a, 1]).item(), kind])
            self.boxes.append(c)
            self.targets.append(target)

    def __len__(self):
        return len(self.photos)

    def __getitem__(self, i):
        return self.photos[i][0], self.targets[i]


def block(inp, out):
    return [nn.Conv2d(inp, out, 3, padding=1,
                      bias=False),
            nn.BatchNorm2d(out), nn.LeakyReLU(0.1)]


class MiniYolo(nn.Module):
    """Four reductions of 2: the 256 photo becomes the 16 grid."""

    def __init__(self, anchors, types=5):
        super().__init__()
        self.A, self.C = len(anchors), types
        self.register_buffer("anchors", anchors)
        self.body = nn.Sequential(
            *block(3, 16), nn.MaxPool2d(2),
            *block(16, 32), nn.MaxPool2d(2),
            *block(32, 64), nn.MaxPool2d(2),
            *block(64, 128), nn.MaxPool2d(2),
            *block(128, 128),
            nn.Conv2d(128, self.A * (5 + types), 1))

    def forward(self, x):
        y = self.body(x)            # N × A·(5+C) × S × S
        return y.view(len(x), self.A, 5 + self.C, S, S)


def loss(y, target, box_weight=5.0):
    """The three parts: object (all anchors), box and type
    (only the ones responsible for a lesion)."""
    has = target[:, :, 0] > 0                  # N × A × S × S
    obj = nn.functional.binary_cross_entropy_with_logits(
        y[:, :, 0], target[:, :, 0], reduction="sum")
    yp = y.permute(0, 1, 3, 4, 2)[has]            # R × (5 + C)
    ap = target.permute(0, 1, 3, 4, 2)[has]       # R × 6
    center = (torch.sigmoid(yp[:, 1:3]) - ap[:, 1:3]) ** 2
    size = (yp[:, 3:5] - ap[:, 3:5]) ** 2
    kind = nn.functional.cross_entropy(
        yp[:, 5:], ap[:, 5].long(), reduction="sum")
    box = center.sum() + size.sum()
    return (obj + box_weight * box + kind) / len(y)


def decode(y, anchors, threshold):
    """Boxes, scores and types of a photo; y: A×(5+C)×S×S."""
    obj = torch.sigmoid(y[:, 0])
    a, i, j = (obj > threshold).nonzero(as_tuple=True)
    t = y[a, 1:5, i, j]
    cx = (j + torch.sigmoid(t[:, 0])) * CELL
    cy = (i + torch.sigmoid(t[:, 1])) * CELL
    w = anchors[a, 0] * t[:, 2].exp()
    h = anchors[a, 1] * t[:, 3].exp()
    probs = y[a, 5:, i, j].softmax(dim=1)
    p_type, kind = probs.max(dim=1)
    boxes = torch.stack([cx - w / 2, cy - h / 2,
                         cx + w / 2, cy + h / 2], dim=1)
    return boxes, obj[a, i, j] * p_type, kind


def detect(net, x, threshold=0.01, nms_threshold=0.3):
    """Detections of a photo, with NMS separate by type."""
    with torch.no_grad():
        y = net(x[None])[0]
    boxes, scores, types = decode(y, net.anchors, threshold)
    kept = []
    for t in types.unique():
        which = (types == t).nonzero().flatten()
        kept.append(which[nms(boxes[which], scores[which],
                              nms_threshold)])
    if kept:
        k = torch.cat(kept)
        return boxes[k], scores[k], types[k]
    return boxes, scores, types
