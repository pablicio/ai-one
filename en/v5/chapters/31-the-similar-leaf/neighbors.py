import matplotlib.pyplot as plt
import torch

from leaf.dataset import CLASSES, STD, MEAN, Leaves
from leaf.siamese import Projection, distances

m = torch.load("features.pt")
(xt, yt), (xv, yv) = m["train"], m["validation"]
projection = Projection()
projection.load_state_dict(torch.load("projection.pt"))
projection.eval()
with torch.no_grad():
    zt, zv = projection(xt), projection(xv)
train, valid = Leaves("train"), Leaves("validation")
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)


def show(ax, x, title):
    image = (x * std + mean).clamp(0, 1)
    ax.imshow(image.permute(1, 2, 0))
    ax.set_title(title, fontsize=7)
    ax.axis("off")


queries = [int((yv == CLASSES.index(c)).nonzero()[0])
           for c in ("phoma", "leaf-miner")]
fig, axes = plt.subplots(2, 6, figsize=(8, 3))
for row, i in zip(axes, queries):
    title = f"query: {CLASSES[yv[i]]}"
    show(row[0], valid[i][0], title)
    d = distances(zv[i][None], zt)[0]
    for ax, j in zip(row[1:], d.argsort()[:5].tolist()):
        caption = f"{CLASSES[yt[j]]} {d[j]:.3f}"
        show(ax, train[j][0], caption)
fig.tight_layout()
fig.savefig("neighbors.png", dpi=300)
