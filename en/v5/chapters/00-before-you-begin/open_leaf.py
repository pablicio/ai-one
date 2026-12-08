import csv

import numpy as np
from PIL import Image

with open("data/raw/photos.csv", encoding="utf-8") as f:
    photos = list(csv.DictReader(f))
print(len(photos), "photos; the first:")
for key, value in photos[0].items():
    print(f"  {key:10} {value}")

photo = np.asarray(Image.open("data/raw/photos/000001.jpg"))
print("shape:", photo.shape, photo.dtype)
print("the middle pixel:", photo[128, 128])
