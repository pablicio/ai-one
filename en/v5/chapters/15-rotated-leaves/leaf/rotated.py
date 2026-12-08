"""The photos in data/rotated: upright and rotated."""
import csv
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset

from leaf.dataset import CLASSES, STD, MEAN

FOLDER = Path("data/rotated")


class Rotated(Dataset):
    """The 400 photos of one folder: "upright" or "rotated"."""

    def __init__(self, which, side=128):
        table = FOLDER / "rotated.csv"
        with open(table, encoding="utf-8") as f:
            self.rows = [x for x in csv.DictReader(f)
                         if x["folder"] == which]
        photos = []
        for x in self.rows:
            name = f"{int(x['photo']):04d}.jpg"
            img = Image.open(FOLDER / which / name)
            img = img.resize((side, side), Image.BOX)
            photos.append(np.array(img))
        self.images = torch.from_numpy(np.stack(photos))
        self.images = self.images.permute(0, 3, 1, 2)
        self.labels = torch.tensor(
            [CLASSES.index(x["truth"]) for x in self.rows])
        self.mean = torch.tensor(MEAN).view(3, 1, 1)
        self.std = torch.tensor(STD).view(3, 1, 1)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        x = self.images[i].float() / 255
        return (x - self.mean) / self.std, self.labels[i]
