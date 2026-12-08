import numpy as np

from leaf.dataset import open_photo, split, table

train = [f for f in table()
         if split(f["farm"]) == "train"]
pixels = np.stack([open_photo(f["photo"]) for f in train]) / 255
print("shape:", pixels.shape)
mean = pixels.mean(axis=(0, 1, 2))
std = pixels.std(axis=(0, 1, 2))
print("mean: ", np.round(mean, 4))
print("std:  ", np.round(std, 4))
