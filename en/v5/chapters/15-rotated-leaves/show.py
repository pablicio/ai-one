import matplotlib.pyplot as plt
import torch
from torchvision.transforms import v2

from leaf.dataset import Leaves

torch.manual_seed(3)
photos = Leaves("train")
raw = photos.images.float() / 255           # without normalizing


def first(cls):
    """The first photo of the class taken on soil."""
    i = next(i for i, f in enumerate(photos.rows)
             if f["truth"] == cls
             and f["background"] == "soil")
    return raw[i]


healthy, sun = first("healthy"), first("sunscald")
ROTATE = v2.Compose([v2.RandomHorizontalFlip(),
                     v2.RandomRotation(180)])
HUES = [0, 0.04, 0.08, 0.15, -0.12]

fig, axes = plt.subplots(2, 6, figsize=(9, 3.4))
for ax in axes[0]:
    ax.imshow(ROTATE(healthy).permute(1, 2, 0))
for ax, h in zip(axes[1], HUES):
    hued = v2.functional.adjust_hue(healthy, h)
    ax.imshow(hued.permute(1, 2, 0))
    ax.set_title(f"hue {h:+.2f}", fontsize=8)
axes[1, 5].imshow(sun.permute(1, 2, 0))
axes[1, 5].set_title("sunscald, for real", fontsize=8)
for ax in axes.flat:
    ax.axis("off")
fig.tight_layout()
fig.savefig("aumentos.png", dpi=300)
