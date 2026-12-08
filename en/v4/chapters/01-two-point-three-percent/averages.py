import matplotlib.pyplot as plt
import numpy as np

from mnist import load

images, labels = load("train")
print("training examples per digit:")
print(np.bincount(labels))

fig, axes = plt.subplots(1, 10, figsize=(10, 1.4))
for d, ax in enumerate(axes):
    mean = images[labels == d].mean(axis=0)
    ax.imshow(mean, cmap="gray_r")
    ax.set_title(str(d))
    ax.axis("off")
fig.tight_layout()
fig.savefig("medias.png", dpi=300)
