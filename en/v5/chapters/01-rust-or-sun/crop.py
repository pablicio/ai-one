import numpy as np
from PIL import Image

photo = np.array(Image.open("data/raw/photos/000068.jpg"))
path = "data/raw/masks/000068.png"
mask = np.array(Image.open(path))
y, x = 153, 162                  # the edge of a pustule
for c, name in enumerate(["red", "green", "blue"]):
    print(name)
    print(photo[y:y + 6, x:x + 6, c])
print("mask (1 leaf, 2 lesion)")
print(mask[y:y + 6, x:x + 6])
