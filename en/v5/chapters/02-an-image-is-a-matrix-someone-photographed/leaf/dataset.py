"""Folha Clara's photos: the table, the split and the Dataset."""
import csv
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset

FOLDER = Path("data/raw")
CLASSES = ["healthy", "rust", "cercospora",
           "leaf-miner", "phoma", "sunscald"]
MEAN = (0.2497, 0.3222, 0.2781)     # of each channel, in training
STD = (0.1302, 0.1033, 0.2348)


def table():
    """The rows of photos.csv, as dictionaries."""
    with open(FOLDER / "photos.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(farm):
    """Train, validation or test, by whole farm."""
    order = np.random.default_rng(5).permutation(40) + 1
    n = int(farm[1:])
    if n in order[:8]:
        return "test"
    if n in order[8:14]:
        return "validation"
    return "train"


def open_photo(photo, side=128):
    """The photo, resized to side × side, as an HWC array."""
    img = Image.open(FOLDER / "photos" / f"{int(photo):06d}.jpg")
    if side != img.width:
        img = img.resize((side, side), Image.BOX)
    return np.array(img)


class Leaves(Dataset):
    """The photos of one split, ready for the network."""

    def __init__(self, which, side=128, label="label",
                 transform=None):
        self.rows = [f for f in table()
                     if split(f["farm"]) == which]
        photos = [open_photo(f["photo"], side) for f in self.rows]
        self.images = torch.from_numpy(np.stack(photos))
        self.images = self.images.permute(0, 3, 1, 2)  # CHW
        self.labels = torch.tensor(
            [CLASSES.index(f[label]) for f in self.rows])
        self.transform = transform
        self.mean = torch.tensor(MEAN).view(3, 1, 1)
        self.std = torch.tensor(STD).view(3, 1, 1)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        x = self.images[i].float() / 255
        if self.transform:
            x = self.transform(x)
        return (x - self.mean) / self.std, self.labels[i]
