import matplotlib.pyplot as plt
import torch
from torch.utils.data import TensorDataset
from torchvision.transforms import v2

from leaf.dataset import CLASSES, STD, MEAN
from leaf.borrowed import extract, extractor, train_head
from leaf.points import RotatedPoints, Heatmaps, angle

mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
net = Heatmaps()
net.load_state_dict(torch.load("points_heatmaps.pt"))
net.eval()
rotated = RotatedPoints("rotated")
with torch.no_grad():
    points = net(rotated.x) * 128
degrees = angle(points)


def straighten(x, g, border):
    """Rotate the photo back; the corners stay black or with the
    mean color of the photo's border."""
    raw = x * std + mean
    color = [0.0, 0.0, 0.0]
    if border:
        ring = torch.cat([raw[:, 0], raw[:, -1],
                          raw[:, :, 0], raw[:, :, -1]], dim=1)
        color = ring.mean(dim=1).tolist()
    back = v2.functional.rotate(raw, g, fill=color)
    return (back - mean) / std


black = torch.stack([straighten(x, g.item(), False)
                     for x, g in zip(rotated.x, degrees)])
borders = torch.stack([straighten(x, g.item(), True)
                       for x, g in zip(rotated.x, degrees)])

# the head from chapter 16, trained on upright leaves
xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
resnet = extractor()
y = torch.tensor([CLASSES.index(v) for v in rotated.truth])
CASES = [("rotated", rotated.x),
         ("straightened, black corners", black),
         ("straightened, border-color corners", borders)]
for name, photos in CASES:
    f, _ = extract(resnet, TensorDataset(photos, y))
    acc = (head(f).argmax(dim=1) == y).float().mean()
    print(f"{name:37} {acc:.1%}")

fig, axes = plt.subplots(2, 4, figsize=(8, 4.2))
for j in range(4):
    top, bot = axes[0, j], axes[1, j]
    top.imshow((rotated.x[j] * std + mean).clamp(0, 1)
               .permute(1, 2, 0))
    tip, petiole = points[j]
    top.plot(*tip, "o", color="yellow", ms=5)
    top.plot(*petiole, "s", color="red", ms=5)
    top.set_title(f"{degrees[j]:.0f}°", fontsize=8)
    bot.imshow((borders[j] * std + mean).clamp(0, 1)
               .permute(1, 2, 0))
for ax in axes.flat:
    ax.axis("off")
fig.tight_layout()
fig.savefig("straightened.png", dpi=300)
