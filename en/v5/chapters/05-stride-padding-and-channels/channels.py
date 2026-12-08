import numpy as np
import torch
import torch.nn.functional as F

from leaf.dataset import open_photo
from leaf.convolution import conv2d

x = open_photo(1).transpose(2, 0, 1) / 255          # (3, 128, 128)
rng = np.random.default_rng(0)
w = rng.normal(size=(4, 3, 3, 3))    # 4 kernels 3×3×3
b = rng.normal(size=4)

for stride, pad in [(1, 0), (1, 1), (2, 1)]:
    mine = conv2d(x, w, b, stride, pad)
    torch_ = F.conv2d(torch.tensor(x)[None], torch.tensor(w),
                      torch.tensor(b), stride=stride,
                      padding=pad)[0].numpy()
    diff = np.abs(mine - torch_).max()
    print(f"stride {stride}, padding {pad}:"
          f" output {mine.shape}, difference {diff:.1e}")
