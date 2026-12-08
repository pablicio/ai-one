import matplotlib.pyplot as plt
import torch
from matplotlib.patches import Rectangle

from leaf.two_stage import detect, examples, faster

net = faster(512)
net.load_state_dict(torch.load("faster_512.pt"))
net.eval()
valid = examples("validation")
# the leaf-miner photo with the most mines in validation
mines = [(a["labels"] == 3).sum() for _, a in valid]
x, target = valid[max(range(len(valid)), key=lambda i: mines[i])]

with torch.no_grad():
    images, _ = net.transform([x])          # 256 → 512
    maps = net.backbone(images.tensors)     # pyramid (FPN)
    proposals, _ = net.rpn(images, maps)    # 1st stage
scale = 256 / 512
print("pyramid maps:",
      {k: tuple(v.shape[-2:]) for k, v in maps.items()})
print(f"RPN proposals: {len(proposals[0])}")
boxes, scores, _ = detect(net, x)           # 2nd stage
print(f"final boxes above 0.5: {(scores > 0.5).sum()};"
      f" lesions in the photo: {len(target['boxes'])}")

fig, axes = plt.subplots(1, 2, figsize=(6, 3.2))
FRAMES = [(axes[0], "first 30 proposals",
           proposals[0][:30] * scale, "cyan"),
          (axes[1], "final boxes", boxes[scores > 0.5],
           "yellow")]
for ax, title, lst, color in FRAMES:
    ax.imshow(x.permute(1, 2, 0))
    for c in lst:
        ax.add_patch(Rectangle(c[:2], *(c[2:] - c[:2]),
                               fill=False, ec=color, lw=0.7))
    ax.set_title(title, fontsize=9)
    ax.axis("off")
fig.tight_layout()
fig.savefig("proposals.png", dpi=300)
