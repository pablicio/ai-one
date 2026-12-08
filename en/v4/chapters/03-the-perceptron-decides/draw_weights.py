import matplotlib.pyplot as plt
import numpy as np

weights = np.load("pesos.npy")
w, b = weights[:784].reshape(28, 28), weights[784]
print(f"bias: {b:.0f}; weights from {w.min():.1f} to {w.max():.1f}")
limit = np.abs(w).max()
fig, ax = plt.subplots(figsize=(3.2, 3.2))
ax.imshow(w, cmap="RdBu_r", vmin=-limit, vmax=limit)
ax.axis("off")
fig.tight_layout()
fig.savefig("pesos.png", dpi=500)
