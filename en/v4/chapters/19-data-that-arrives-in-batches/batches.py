import matplotlib.pyplot as plt
import torch
from torch.utils.data import DataLoader

from reader.data import MNIST, CardBoxes

for split in ["train", "validation", "test"]:
    n = len(CardBoxes(split))
    print(f"written boxes, {split}: {n:,}")
print(f"MNIST, train: {len(MNIST('train')):,}")

boxes = CardBoxes("train")
torch.manual_seed(0)
batches = DataLoader(boxes, batch_size=64, shuffle=True)
x, y = next(iter(batches))
print(f"images in a batch: {tuple(x.shape)} {x.dtype}")
print(f"labels in a batch: {tuple(y.shape)} {y.dtype}")
print(f"{len(batches)} batches per epoch")

fig, axes = plt.subplots(4, 8, figsize=(8, 4.4))
for ax, img, r in zip(axes.flat, x, y):
    ax.imshow(img, cmap="gray_r")
    ax.set_title(str(r.item()), fontsize=9)
    ax.axis("off")
fig.tight_layout()
fig.savefig("lote.png", dpi=300)
