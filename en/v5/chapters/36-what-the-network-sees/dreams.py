import matplotlib.pyplot as plt
import torch

from leaf.dataset import CLASSES, STD, MEAN
from leaf.borrowed import extractor, train_head
from leaf.train import set_seed

set_seed(0, cores=4)
xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
net = torch.nn.Sequential(extractor(), head)
for p in net.parameters():
    p.requires_grad_(False)
mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
fig, axes = plt.subplots(1, 6, figsize=(9, 1.9))
for ax, c in zip(axes, range(6)):
    x = 0.1 * torch.randn(1, 3, 128, 128)
    x.requires_grad_(True)
    optimizer = torch.optim.Adam([x], lr=0.05)
    for step in range(200):
        dx, dy = torch.randint(-4, 5, (2,)).tolist()
        shaken = torch.roll(x, (dx, dy), dims=(2, 3))
        score = net(shaken)[0, c]
        optimizer.zero_grad()
        (-score + 0.01 * x.pow(2).mean()).backward()
        optimizer.step()
    img = (x.detach()[0] * std + mean).clamp(0, 1)
    ax.imshow(img.permute(1, 2, 0))
    ax.set_title(CLASSES[c], fontsize=8)
    ax.axis("off")
    print(f"{CLASSES[c]:14} final score {score.item():6.1f}")
fig.tight_layout()
fig.savefig("dreams.png", dpi=300)
