"""The reader's data as a PyTorch Dataset."""
import numpy as np
import torch
from torch.utils.data import Dataset

from reader.crop import box, like_mnist, blank
from mnist import load


def answer_digits(answer, zeros):
    """The three labels; None is a blank box."""
    if answer < 0:
        return [None, None, None]
    text = f"{answer:03d}" if zeros else f"{answer:>3d}"
    return [None if c == " " else int(c) for c in text]


class CardBoxes(Dataset):
    """Each written box of the winter cards, cropped."""

    def __init__(self, split, transform=None):
        d = np.load("data/raw/winter_cards.npz")
        chosen = np.where(d["splits"] == split)[0]
        images, labels, origin = [], [], []
        for n in chosen:
            sheet = d["sheets"][n]
            for q, answer in enumerate(d["answers"][n]):
                zeros = d["zeros"][n]
                lab = answer_digits(answer, zeros)
                for k, r in enumerate(lab):
                    ink = box(sheet, q, k)
                    if r is None or blank(ink):
                        continue
                    images.append(like_mnist(ink))
                    labels.append(r)
                    origin.append((d["applications"][n], q, k))
        self.images = torch.tensor(np.stack(images))
        self.labels = torch.tensor(labels)
        self.origin = origin
        self.transform = transform

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        x = self.images[i]
        if self.transform:
            x = self.transform(x)
        return x, self.labels[i]


class MNIST(Dataset):
    """Chapter 0's MNIST, as tensors from 0 to 1."""

    def __init__(self, split):
        images, labels = load(split)
        self.images = torch.tensor(images / 255,
                                   dtype=torch.float32)
        self.labels = torch.tensor(labels).long()

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        return self.images[i], self.labels[i]
