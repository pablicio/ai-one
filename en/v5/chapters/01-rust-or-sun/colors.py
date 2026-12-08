import csv

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

FOLDER = "data/raw"
with open(f"{FOLDER}/photos.csv", encoding="utf-8") as f:
    photos = list(csv.DictReader(f))
means = {}
for photo in photos:
    n = int(photo["photo"])
    img = np.array(Image.open(f"{FOLDER}/photos/{n:06d}.jpg"))
    m = np.array(Image.open(f"{FOLDER}/masks/{n:06d}.png"))
    for name, value in [(photo["truth"], 2), ("leaf", 1)]:
        if (m == value).any():
            mean = img[m == value].mean(axis=0)
            means.setdefault(name, []).append(mean)

print(f"{'':14} {'photos':>5}   R      G      B")
for name, v in means.items():
    r, g, b = np.mean(v, axis=0)
    print(f"{name:14} {len(v):5} {r:6.1f} {g:6.1f} {b:6.1f}")

fig, ax = plt.subplots(figsize=(5, 4))
for name, v in means.items():
    v = np.array(v)[:300]
    ax.scatter(v[:, 0], v[:, 1], s=4, label=name)
ax.set_xlabel("mean red")
ax.set_ylabel("mean green")
ax.legend(fontsize=7, markerscale=3)
fig.tight_layout()
fig.savefig("colors.png", dpi=300)
