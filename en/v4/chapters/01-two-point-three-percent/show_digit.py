import numpy as np

from mnist import load

images, labels = load("test")
image = images[0]
print(f"label: {labels[0]}; shape: {image.shape}")
SHADES = " .:-=+*#%@"
for row in image:
    text = "".join(SHADES[int(v) * 10 // 256] for v in row)
    if text.strip():
        print(text.rstrip())

vector = image.reshape(784)    # the rows, one after another
print(f"\nvector: shape {vector.shape},"
      f" from {vector.min()} to {vector.max()}")
print(f"pixels with ink: {np.count_nonzero(vector)} of 784")
print("row 10 of the image is the slice 280 to 307 of the vector:")
np.set_printoptions(linewidth=60)
print(vector[280:308])
