"""Read MNIST from the IDX format, the 1998 original, with NumPy."""
import gzip
from pathlib import Path

import numpy as np

FOLDER = Path("data/raw/mnist")
PREFIX = {"train": "train", "test": "t10k"}


def _idx(path):
    with gzip.open(path, "rb") as f:
        data = f.read()
    dims = data[3]                         # how many dimensions
    # the sizes: 4-byte integers, most significant first
    sizes = np.frombuffer(data, ">u4", count=dims,
                          offset=4)
    start = 4 + 4 * dims
    values = np.frombuffer(data, np.uint8, offset=start)
    return values.reshape(sizes)


def load(split="train"):
    """Images (n, 28, 28) from 0 to 255 and the labels (n,)."""
    p = PREFIX[split]
    images = _idx(FOLDER / f"{p}-images-idx3-ubyte.gz")
    labels = _idx(FOLDER / f"{p}-labels-idx1-ubyte.gz")
    return images, labels
