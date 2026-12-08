import matplotlib.pyplot as plt
import numpy as np

from leaf.convolution import toeplitz

K = np.arange(1, 10).reshape(3, 3)
T = toeplitz(K, 8)                      # 8 × 8 image
print("T:", T.shape, f"· nonzeros: {(T != 0).mean():.1%}")
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.imshow(np.where(T == 0, np.nan, T), cmap="viridis")
ax.set_xlabel("input pixel (64)")
ax.set_ylabel("output pixel (36)")
fig.tight_layout()
fig.savefig("toeplitz.png", dpi=300)
