"""Swap the photos' background, using the leaf mask."""
import numpy as np
import torch
from PIL import Image

from data.camera import background
from leaf.dataset import FOLDER, Leaves

KINDS = ("soil", "litter", "table")


def bank(kinds, how_many, side=128, seed=0):
    """New backgrounds from the generator, reduced, as a CHW tensor."""
    s = np.random.default_rng(seed)
    bgs = []
    for kind in kinds:
        for _ in range(how_many):
            img = Image.fromarray((background(s, kind) * 255)
                                  .astype(np.uint8))
            bgs.append(np.array(img.resize((side, side),
                                           Image.BOX)))
    bgs = torch.from_numpy(np.stack(bgs))
    return bgs.permute(0, 3, 1, 2)


class SwappedBackground(Leaves):
    """Photos with the leaf cut out on a background from the bank.

    With `kind`, each photo gets a fixed background of that kind;
    without it, a background drawn each time the photo is asked for."""

    def __init__(self, which, kind=None, side=128,
                 transform=None):
        super().__init__(which, side, transform=transform)
        masks = []
        for row in self.rows:
            name = f"{int(row['photo']):06d}.png"
            m = Image.open(FOLDER / "masks" / name)
            m = m.resize((side, side), Image.NEAREST)
            masks.append(np.array(m) > 0)
        self.leaf = torch.from_numpy(np.stack(masks))
        self.leaf = self.leaf[:, None]          # N×1×H×W
        self.kind = kind
        kinds = [kind] if kind else KINDS
        self.backgrounds = bank(kinds, 40, side)

    def __getitem__(self, i):
        if self.kind:
            k = i % len(self.backgrounds)
        else:
            k = torch.randint(len(self.backgrounds), ()).item()
        img = torch.where(self.leaf[i], self.images[i],
                          self.backgrounds[k])
        x = img.float() / 255
        if self.transform:
            x = self.transform(x)
        return (x - self.mean) / self.std, self.labels[i]
