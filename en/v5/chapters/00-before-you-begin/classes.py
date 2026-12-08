import csv

import matplotlib.pyplot as plt
from PIL import Image

with open("data/raw/photos.csv", encoding="utf-8") as f:
    photos = list(csv.DictReader(f))
CLASSES = ["healthy", "rust", "cercospora",
           "leaf-miner", "phoma", "sunscald"]
fig, axes = plt.subplots(2, 6, figsize=(9, 3.4))
for j, cls in enumerate(CLASSES):
    of_class = [f for f in photos if f["truth"] == cls]
    for i in range(2):
        number = int(of_class[i]["photo"])
        path = f"data/raw/photos/{number:06d}.jpg"
        img = Image.open(path)
        axes[i, j].imshow(img)
        axes[i, j].axis("off")
    axes[0, j].set_title(cls, fontsize=9)
fig.tight_layout()
fig.savefig("classes.png", dpi=300)
