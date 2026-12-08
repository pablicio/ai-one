import matplotlib.pyplot as plt
import numpy as np
import torch
from PIL import Image

photo = np.array(Image.open("data/raw/photos/000068.jpg"))
print("shape:", photo.shape, "· dtype:", photo.dtype)
print("min and max value:", photo.min(), photo.max())
for name, (y, x) in {"pustule": (61, 103), "leaf": (150, 128),
                     "soil": (20, 20)}.items():
    print(f"{name:8} row {y:3}, column {x:3}: {photo[y, x]}")

# in PyTorch, channels come first and values go from 0 to 1
tensor = torch.from_numpy(photo).permute(2, 0, 1).float() / 255
print("tensor:", tuple(tensor.shape), tensor.dtype)
print("the same pixel:", tensor[:, 61, 103])

fig, axes = plt.subplots(1, 4, figsize=(9, 2.6))
axes[0].imshow(photo)
axes[0].set_title("the photo")
for c, name in enumerate(["red", "green", "blue"], 1):
    axes[c].imshow(photo[:, :, c - 1], cmap="gray", vmin=0,
                   vmax=255)
    axes[c].set_title(name)
for ax in axes:
    ax.axis("off")
fig.tight_layout()
fig.savefig("channels.png", dpi=300)
