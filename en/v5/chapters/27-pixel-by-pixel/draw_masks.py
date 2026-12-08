import matplotlib.pyplot as plt
import torch
from matplotlib.colors import ListedColormap

from leaf.dataset import STD, MEAN
from leaf.unet import Masks, UNet

valid = Masks("validation")
nets = {}
VERSIONS = [("no skips", "no_skips.pt", False),
            ("U-Net", "unet.pt", True)]
for name, file, skips in VERSIONS:
    nets[name] = UNet(skips=skips)
    nets[name].load_state_dict(torch.load(file))
    nets[name].eval()
COLORS = ListedColormap(["black", "green", "orange"])
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
# three photos with plenty of lesion
area = (valid.masks == 2).flatten(1).sum(dim=1)
order = area.argsort(descending=True)
chosen = order[[5, 40, 80]].tolist()
fig, axes = plt.subplots(3, 4, figsize=(7, 5.4))
for row, i in zip(axes, chosen):
    x, m = valid[i]
    row[0].imshow((x * std + mean).clamp(0, 1)
                  .permute(1, 2, 0))
    row[1].imshow(m, cmap=COLORS, vmin=0, vmax=2)
    for ax, (name, net) in zip(row[2:], nets.items()):
        with torch.no_grad():
            p = net(x[None]).argmax(dim=1)[0]
        ax.imshow(p, cmap=COLORS, vmin=0, vmax=2)
for ax, title in zip(axes[0], ["photo", "true mask",
                               "no skips", "U-Net"]):
    ax.set_title(title, fontsize=8)
for ax in axes.flat:
    ax.axis("off")
fig.tight_layout()
fig.savefig("masks.png", dpi=300)
