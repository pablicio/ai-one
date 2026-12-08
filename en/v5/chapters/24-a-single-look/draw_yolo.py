import matplotlib.pyplot as plt
import torch
from matplotlib.patches import Rectangle

from leaf.dataset import STD, MEAN
from leaf.yolo import TYPES, Grid, MiniYolo, detect

anchors = torch.load("anchors.pt")
valid = Grid("validation", anchors)
net = MiniYolo(anchors)
net.load_state_dict(torch.load("yolo.pt"))
net.eval()
COLORS = ["orange", "magenta", "cyan", "red", "yellow"]
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
# the first photo of each of four types
chosen = []
for t in (0, 1, 3, 4):
    for i, c in enumerate(valid.boxes):
        if len(c) and (c[:, 4] == t).all():
            chosen.append(i)
            break


def count(n, one, several):
    return f"{n} {one if n == 1 else several}"


fig, axes = plt.subplots(1, 4, figsize=(8, 2.4))
for ax, i in zip(axes, chosen):
    x = valid[i][0]
    image = (x * std + mean).clamp(0, 1)
    ax.imshow(image.permute(1, 2, 0))
    boxes, scores, types = detect(net, x)
    for c, n, t in zip(boxes, scores, types):
        if n > 0.3:
            ax.add_patch(Rectangle(c[:2], *(c[2:] - c[:2]),
                                   fill=False, lw=0.9,
                                   ec=COLORS[t]))
    true = TYPES[int(valid.boxes[i][0, 4])]
    n = (scores > 0.3).sum().item()
    lesions = len(valid.boxes[i])
    title = (f"{true}: {count(lesions, 'lesion', 'lesions')}, "
             + count(n, "box", "boxes"))
    ax.set_title(title, fontsize=7)
    ax.axis("off")
fig.tight_layout()
fig.savefig("yolo.png", dpi=300)
