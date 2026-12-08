import matplotlib.pyplot as plt
import torch

from leaf.dataset import CLASSES

x, y = torch.load("features.pt")["validation"]
centered = x - x.mean(dim=0)              # 449 × 512
U, S, Vt = torch.linalg.svd(centered, full_matrices=False)
plane = centered @ Vt[:2].T               # 449 × 2
part = S[:2] ** 2 / (S ** 2).sum()
print("variance in the two directions:", part.numpy().round(3))

fig, ax = plt.subplots(figsize=(6, 4.2))
for i, cls in enumerate(CLASSES):
    points = plane[y == i]
    ax.scatter(points[:, 0], points[:, 1], s=9, label=cls)
ax.set_xlabel("first component")
ax.set_ylabel("second component")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig("mapa.png", dpi=300)
