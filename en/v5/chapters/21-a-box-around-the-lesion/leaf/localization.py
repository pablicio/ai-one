"""A network that classifies the photo and regresses a box."""
import torch
from torch import nn
from torch.utils.data import Dataset

from leaf.boxes import from_set
from leaf.dataset import Leaves
from leaf.networks import pool_block


class Lesions(Dataset):
    """Photo, class and one box per photo, in fractions of the side.

    target="largest": the box of the largest lesion; target="union":
    the box that covers all the lesions in the photo."""

    def __init__(self, which, target):
        self.photos = Leaves(which)
        boxes = from_set()
        targets, counts = [], []
        for row in self.photos.rows:
            c = boxes.get(row["photo"], torch.zeros(0, 4))
            counts.append(len(c))
            if len(c) == 0:
                targets.append(torch.zeros(4))
            elif target == "largest":
                sides = c[:, 2:] - c[:, :2]
                targets.append(c[sides.prod(dim=1).argmax()])
            else:
                top = c[:, :2].min(dim=0).values
                bot = c[:, 2:].max(dim=0).values
                targets.append(torch.cat([top, bot]))
        self.boxes = torch.stack(targets) / 256
        self.counts = torch.tensor(counts)

    def __len__(self):
        return len(self.photos)

    def __getitem__(self, i):
        x, y = self.photos[i]
        return x, y, self.boxes[i], self.counts[i] > 0


class LocalNet(nn.Module):
    """The body of the network with global average and two heads."""

    def __init__(self):
        super().__init__()
        self.body = nn.Sequential(
            *pool_block(3, 16), *pool_block(16, 32),
            *pool_block(32, 64), *pool_block(64, 64),
            nn.AdaptiveAvgPool2d(1), nn.Flatten())
        self.cls = nn.Linear(64, 6)
        self.box = nn.Linear(64, 4)

    def forward(self, x):
        h = self.body(x)
        return self.cls(h), torch.sigmoid(self.box(h))


def loss(out, y, box, has, weight=5.0):
    """Class cross-entropy plus L1 of the box, only on
    photos that have a lesion."""
    scores, predicted = out
    cls = nn.functional.cross_entropy(scores, y)
    if not has.any():
        return cls
    return cls + weight * nn.functional.l1_loss(predicted[has],
                                                box[has])
