import matplotlib.pyplot as plt
import torch
from matplotlib.patches import Rectangle

from leaf.boxes import from_set
from leaf.dataset import STD, MEAN
from leaf.localization import Lesions, LocalNet

valid = Lesions("validation", "largest")
all_of_them = from_set()
nets = {}
for target in ("largest", "union"):
    nets[target] = LocalNet()
    nets[target].load_state_dict(torch.load(f"local_{target}.pt"))
    nets[target].eval()
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
# two photos with one lesion and two with many
one = (valid.counts == 1).nonzero().flatten()[:2]
many = (valid.counts >= 6).nonzero().flatten()[:2]
fig, axes = plt.subplots(1, 4, figsize=(8, 2.3))
for ax, i in zip(axes, torch.cat([one, many]).tolist()):
    x = valid[i][0]
    image = (x * std + mean).clamp(0, 1)
    ax.imshow(image.permute(1, 2, 0))
    photo = valid.photos.rows[i]["photo"]
    for c in all_of_them[photo] / 2:         # from 256 to 128
        ax.add_patch(Rectangle(c[:2], *(c[2:] - c[:2]),
                               fill=False, ec="white", lw=0.6))
    for target, color in (("largest", "red"), ("union", "yellow")):
        with torch.no_grad():
            c = nets[target](x[None])[1][0] * 128
        ax.add_patch(Rectangle(c[:2], *(c[2:] - c[:2]),
                               fill=False, ec=color, lw=1.2,
                               ls="--"))
    n = valid.counts[i].item()
    ax.set_title("1 lesion" if n == 1 else f"{n} lesions",
                 fontsize=8)
    ax.axis("off")
fig.tight_layout()
fig.savefig("boxes.png", dpi=300)
