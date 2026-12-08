import time

import numpy as np
import torch
import torch.nn.functional as F

from leaf.dataset import open_photo
from leaf.convolution import conv2d, conv2d_matrix, im2col

x = open_photo(1).transpose(2, 0, 1) / 255        # (3, 128, 128)
rng = np.random.default_rng(0)
w = rng.normal(size=(16, 3, 3, 3))
b = rng.normal(size=16)


def measure(name, function):
    """The best of five times, in milliseconds."""
    times = []
    for _ in range(5):
        start = time.perf_counter()
        y = function()
        times.append(time.perf_counter() - start)
    print(f"{name:26} {min(times) * 1000:9.1f} ms")
    return y


loops = measure("loops (ch. 5)", lambda: conv2d(x, w, b, 1, 1))
cols = measure("im2col: build the columns",
               lambda: im2col(x, 3, 1, 1)[0])
measure("im2col: multiply",
        lambda: w.reshape(16, 27) @ cols + b[:, None])
mat = measure("im2col: all of it",
              lambda: conv2d_matrix(x, w, b, 1, 1))
xt, wt, bt = (torch.tensor(a, dtype=torch.float32)
              for a in (x, w, b))
pt = measure("PyTorch F.conv2d",
             lambda: F.conv2d(xt[None], wt, bt, padding=1)[0])
for name, other in [("im2col", mat), ("PyTorch", pt.numpy())]:
    diff = np.abs(loops - other).max()
    print(f"loops against {name}: difference {diff:.1e}")
