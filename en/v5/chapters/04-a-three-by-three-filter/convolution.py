import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy import signal

from leaf.convolution import correlate

photo = Image.open("data/raw/photos/000011.jpg")
gray = np.array(photo.convert("L"), float)       # 256 × 256
gray = gray[20:236, 60:196]                      # only the leaf
KERNELS = {
    "mean": np.full((3, 3), 1 / 9),
    "sharpen": np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]]),
    "Sobel x": np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]),
    "Sobel y": np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]]),
}
outputs = {}
for name, k in KERNELS.items():
    outputs[name] = correlate(gray, k)
    scipy = signal.correlate2d(gray, k, mode="valid")
    diff = np.abs(outputs[name] - scipy).max()
    print(f"{name:8} output {outputs[name].shape},"
          f" difference from SciPy {diff:.1e}")
edge = np.hypot(outputs["Sobel x"], outputs["Sobel y"])

fig, axes = plt.subplots(1, 5, figsize=(10, 2.4))
panels = [("gray", gray), ("mean", outputs["mean"]),
          ("sharpen", outputs["sharpen"]),
          ("Sobel x", outputs["Sobel x"]), ("edge", edge)]
for ax, (name, img) in zip(axes, panels):
    ax.imshow(img, cmap="gray")
    ax.set_title(name)
    ax.axis("off")
fig.tight_layout()
fig.savefig("nucleos.png", dpi=300)
