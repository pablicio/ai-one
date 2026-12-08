import matplotlib.pyplot as plt
import torch
from matplotlib.patches import Rectangle
from torchvision.ops import nms as nms_torchvision

from leaf.dataset import STD, MEAN
from leaf.detection import Windows, decode, nms
from leaf.detection import window_net

valid = Windows("validation")
net = window_net()
net.load_state_dict(torch.load("windows.pt"))
net.eval()

# the photo of a single lesion with the most boxes before suppression
best, most = None, -1
with torch.no_grad():
    for i in range(len(valid)):
        if len(valid.boxes[i]) == 1:
            out = net(valid[i][0][None])[0]
            boxes, scores = decode(out)
            if len(boxes) > most:
                best, most = i, len(boxes)
x = valid[best][0]
with torch.no_grad():
    boxes, scores = decode(net(x[None])[0])
print(f"photo {valid.photos.rows[best]['photo']}: 1 lesion,"
      f" {len(boxes)} boxes above 0.5")
ordered = scores.sort(descending=True).values
print("scores:", ordered.numpy().round(2))
hand = nms(boxes, scores, 0.3)
ready = nms_torchvision(boxes, scores, 0.3)
print("kept by hand:", hand.tolist(),
      " by torchvision:", ready.tolist())

image = (x * torch.tensor(STD).view(3, 1, 1)
         + torch.tensor(MEAN).view(3, 1, 1)).clamp(0, 1)
fig, axes = plt.subplots(1, 2, figsize=(6, 3.2))
FRAMES = [(axes[0], "before", range(len(boxes))),
          (axes[1], "after", hand.tolist())]
for ax, title, which in FRAMES:
    ax.imshow(image.permute(1, 2, 0))
    for k in which:
        c = boxes[k]
        ax.add_patch(Rectangle(c[:2], *(c[2:] - c[:2]),
                               fill=False, ec="yellow",
                               lw=0.8))
    truth = valid.boxes[best][0]
    ax.add_patch(Rectangle(truth[:2], *(truth[2:] - truth[:2]),
                           fill=False, ec="white", lw=1.2,
                           ls="--"))
    ax.set_title(title, fontsize=9)
    ax.axis("off")
fig.tight_layout()
fig.savefig("nms.png", dpi=300)
