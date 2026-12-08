"""Segmentation: the masks, the U-Net, the loss and the measures."""
import numpy as np
import torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset

from leaf.dataset import FOLDER, Leaves

PIXEL_CLASSES = ["background", "leaf", "lesion"]


class Masks(Dataset):
    """256 photos and the mask of each pixel: 0, 1 or 2."""

    def __init__(self, which):
        self.photos = Leaves(which, side=256)
        masks = []
        for row in self.photos.rows:
            name = f"{int(row['photo']):06d}.png"
            masks.append(np.array(Image.open(
                FOLDER / "masks" / name)))
        self.masks = torch.from_numpy(np.stack(masks))
        self.masks = self.masks.long()

    def __len__(self):
        return len(self.photos)

    def __getitem__(self, i):
        return self.photos[i][0], self.masks[i]


def pair(inp, out):
    """Two 3 × 3 convolutions with normalization and ReLU."""
    return nn.Sequential(
        nn.Conv2d(inp, out, 3, padding=1, bias=False),
        nn.BatchNorm2d(out), nn.ReLU(),
        nn.Conv2d(out, out, 3, padding=1, bias=False),
        nn.BatchNorm2d(out), nn.ReLU())


class UNet(nn.Module):
    """Three downs and three ups; with `skips`, each up
    joins (concatenates) the down map of the same resolution."""

    def __init__(self, base=16, classes=3, skips=True):
        super().__init__()
        c = [base, 2 * base, 4 * base, 8 * base]
        self.skips = skips
        self.down = nn.ModuleList([pair(3, c[0]),
                                   pair(c[0], c[1]),
                                   pair(c[1], c[2])])
        self.bottom = pair(c[2], c[3])
        self.up = nn.ModuleList(
            [nn.ConvTranspose2d(c[i + 1], c[i], 2, stride=2)
             for i in (2, 1, 0)])
        joined = 2 if skips else 1
        self.join = nn.ModuleList(
            [pair(joined * c[i], c[i]) for i in (2, 1, 0)])
        self.out = nn.Conv2d(c[0], classes, 1)

    def forward(self, x):
        saved = []
        for layer in self.down:
            x = layer(x)
            saved.append(x)                # for the skip
            x = nn.functional.max_pool2d(x, 2)
        x = self.bottom(x)
        for up, join, g in zip(self.up, self.join,
                               reversed(saved)):
            x = up(x)
            if self.skips:
                x = torch.cat([g, x], dim=1)   # side by side
            x = join(x)
        return self.out(x)                   # N × 3 × H × W


def soft_dice(scores, mask, eps=1.0):
    """1 − mean Dice of the classes, with probabilities."""
    p = scores.softmax(dim=1)
    target = nn.functional.one_hot(mask, p.shape[1])
    target = target.permute(0, 3, 1, 2).float()
    inter = (p * target).sum(dim=(0, 2, 3))
    total = p.sum(dim=(0, 2, 3)) + target.sum(dim=(0, 2, 3))
    return 1 - ((2 * inter + eps) / (total + eps)).mean()


def metrics(predicted, true, classes=3):
    """Dice and IoU of each class, summing all the pixels."""
    dice, iou = [], []
    for c in range(classes):
        p, a = predicted == c, true == c
        inter = (p & a).sum().item()
        total = p.sum().item() + a.sum().item()
        dice.append(2 * inter / total)
        iou.append(inter / (total - inter))
    return dice, iou
