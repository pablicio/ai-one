import csv

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

with open("data/raw/boxes.csv", encoding="utf-8") as f:
    boxes = list(csv.DictReader(f))
width = np.array([min(int(c["x1"]) - int(c["x0"]),
                      int(c["y1"]) - int(c["y0"]))
                  for c in boxes])
print(f"{len(width)} lesions; smallest side of the box, in pixels:")
for side in (256, 128, 64, 32):
    k = width * side / 256
    print(f"  photo of {side:3}: median {np.median(k):5.1f},"
          f" smaller than 3 pixels: {(k < 3).mean():6.1%}")

photo = Image.open("data/raw/photos/000011.jpg")
fig, axes = plt.subplots(1, 4, figsize=(9, 2.6))
axes[0].imshow(photo)
axes[0].set_title("256 × 256")
methods = [("nearest", Image.NEAREST),
           ("bilinear", Image.BILINEAR),
           ("mean (BOX)", Image.BOX)]
for ax, (name, method) in zip(axes[1:], methods):
    ax.imshow(photo.resize((48, 48), method))
    ax.set_title(f"48 × 48, {name}")
for ax in axes:
    ax.axis("off")
fig.tight_layout()
fig.savefig("tamanho.png", dpi=300)
