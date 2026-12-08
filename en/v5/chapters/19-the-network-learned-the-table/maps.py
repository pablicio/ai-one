import matplotlib.pyplot as plt
import torch

from leaf.dataset import CLASSES, STD, MEAN, Leaves
from leaf.backgrounds import SwappedBackground
from leaf.look import gradcam
from leaf.networks import global_net

valid = Leaves("validation")
on_table = SwappedBackground("validation", "table")


def first(data, cls, background):
    """The first photo of the class with the requested background."""
    for i, row in enumerate(data.rows):
        pair = (row["truth"], row["background"])
        if pair == (cls, background):
            return data[i][0]


photos = [
    ("rust on the table", first(valid, "rust", "table")),
    ("healthy, swapped table",
     first(on_table, "healthy", "soil"))]
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
NAMES = ("usual", "hue", "hue_bg")
fig, axes = plt.subplots(2, 4, figsize=(8, 4.3))
for row, (title, x) in zip(axes, photos):
    image = (x * std + mean).clamp(0, 1).permute(1, 2, 0)
    row[0].imshow(image)
    row[0].set_title(title, fontsize=8)
    for ax, name in zip(row[1:], NAMES):
        net = global_net()
        net.load_state_dict(torch.load(f"{name}.pt"))
        cls = net(x[None]).argmax().item()
        cam = gradcam(net, net[10], x[None])[0]
        ax.imshow(image)
        ax.imshow(cam, cmap="jet", alpha=0.45)
        ax.set_title(f"{name}: {CLASSES[cls]}", fontsize=8)
for ax in axes.flat:
    ax.axis("off")
fig.tight_layout()
fig.savefig("gradcam.png", dpi=300)
