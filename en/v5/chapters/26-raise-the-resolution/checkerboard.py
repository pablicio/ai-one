import matplotlib.pyplot as plt
import numpy as np
import torch
from PIL import Image
from torch.nn import functional as F

from leaf.dataset import FOLDER

# how many times each output pixel is summed: kernel of ones
for k in (3, 4):
    ones = torch.ones(1, 1, 4, 4)
    count = F.conv_transpose2d(ones, torch.ones(1, 1, k, k),
                               stride=2)
    size = tuple(count.shape[-2:])
    print(f"kernel {k} × {k}, stride 2: output {size}")
    print(count[0, 0, :7, :7].int().numpy())

# the mask of a leaf, reduced to 16 × 16 and enlarged to 64
m = Image.open(FOLDER / "masks" / "000001.png")
m = np.array(m.resize((16, 16), Image.BOX)) > 0
x = torch.tensor(m.astype(np.float32))[None, None]
transp = F.conv_transpose2d(x, torch.ones(1, 1, 3, 3) / 2.25,
                            stride=2, padding=1,
                            output_padding=1)
transp = F.interpolate(transp, size=64, mode="nearest")
bilinear = F.interpolate(x, size=64, mode="bilinear")
FRAMES = [(x, "16 × 16 mask"),
          (transp, "3 × 3 transpose, stride 2"),
          (bilinear, "bilinear interpolation")]
fig, axes = plt.subplots(1, 3, figsize=(7, 2.5))
for ax, (img, title) in zip(axes, FRAMES):
    ax.imshow(img[0, 0], cmap="gray", vmin=0, vmax=1.5,
              interpolation="nearest")
    ax.set_title(title, fontsize=8)
    ax.axis("off")
fig.tight_layout()
fig.savefig("checkerboard.png", dpi=300)
