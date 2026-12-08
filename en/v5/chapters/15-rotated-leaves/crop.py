import numpy as np
import torch
from PIL import Image
from torchvision.transforms import v2

from leaf.dataset import CLASSES, FOLDER, split, table

torch.manual_seed(0)
photos = [f for f in table() if split(f["farm"]) == "train"
          and f["truth"] != "healthy"]
print("sick photos in training:", len(photos))
SCALES = [(0.08, 1.0), (0.5, 1.0)]
empty = {c: [0, 0] for c in CLASSES[1:]}
for k, scale in enumerate(SCALES):
    for f in photos:
        name = f"{int(f['photo']):06d}.png"
        mask = Image.open(FOLDER / "masks" / name)
        mask = np.array(mask)
        for _ in range(10):
            i, j, h, w = v2.RandomResizedCrop.get_params(
                torch.zeros(1, 256, 256), scale,
                (3 / 4, 4 / 3))
            none = not (mask[i:i + h, j:j + w] == 2).any()
            empty[f["truth"]][k] += none
print("crops with no lesion  area ≥ 8%  area ≥ 50%")
for cls, (small, large) in empty.items():
    n = 10 * sum(f["truth"] == cls for f in photos)
    print(f"{cls:18} {small / n:9.0%} {large / n:11.0%}")
