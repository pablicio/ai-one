import time

import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset

from reader.data import MNIST
from reader.crop import box, like_mnist, blank


class CropOnDemand(Dataset):
    """Crop each box only when it is asked for: expensive work."""

    def __init__(self):
        d = np.load("data/raw/winter_cards.npz")
        self.sheets = d["sheets"][:180]
        self.list = [(n, q, k) for n in range(180)
                     for q in range(10) for k in range(3)]

    def __len__(self):
        return len(self.list)

    def __getitem__(self, i):
        n, q, k = self.list[i]
        ink = box(self.sheets[n], q, k)
        if blank(ink):
            return torch.zeros(28, 28)
        return torch.from_numpy(like_mnist(ink))


for name, data in [("MNIST, already in memory", MNIST("train")),
                   ("cards, cropping", CropOnDemand())]:
    for n in (0, 2):
        batches = DataLoader(data, batch_size=64, num_workers=n)
        start = time.perf_counter()
        for _ in batches:
            pass
        s = time.perf_counter() - start
        print(f"{name:22} num_workers={n}: {s:5.1f} s")
