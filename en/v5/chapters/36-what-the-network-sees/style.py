import matplotlib.pyplot as plt
import torch

from leaf.dataset import CLASSES, STD, MEAN, Leaves
from leaf.borrowed import Renormalize, extractor
from leaf.borrowed import train_head
from leaf.train import set_seed

set_seed(0, cores=4)
xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
net = extractor()
r = net[1]
for p in net.parameters():
    p.requires_grad_(False)
valid = Leaves("validation")


def first(cls):
    """The first photo of the class on soil."""
    for i, f in enumerate(valid.rows):
        if f["truth"] == cls and f["background"] == "soil":
            return valid[i][0]


def layers(x):
    """The maps of three stages of ResNet-18."""
    x = Renormalize()(x)
    x = r.maxpool(r.relu(r.bn1(r.conv1(x))))
    a = r.layer1(x)
    b = r.layer2(a)
    return [a, b, r.layer3(b)]


def gram(m):
    """The Gram matrix: correlation among the channels, C × C."""
    n, c, h, w = m.shape
    f = m.reshape(c, h * w)
    return f @ f.T / (h * w)


def cls(x):
    with torch.no_grad():
        p = head(net(x[None])).softmax(dim=1)[0]
    return f"{CLASSES[p.argmax()]} {p.max():.0%}"


content, style = first("healthy"), first("rust")
target_c = [m.detach() for m in layers(content[None])]
target_e = [gram(m).detach() for m in layers(style[None])]
image = content.clone()[None].requires_grad_(True)
optimizer = torch.optim.Adam([image], lr=0.03)
for step in range(300):
    optimizer.zero_grad()
    maps = layers(image)
    loss_c = (maps[2] - target_c[2]).pow(2).mean()
    loss_e = sum((gram(m) - g).pow(2).mean()
                 for m, g in zip(maps, target_e))
    (loss_c + 1e3 * loss_e).backward()
    optimizer.step()
result = image.detach()[0]
for name, x in (("healthy (content)", content),
                ("rust (style)", style),
                ("healthy with the texture", result)):
    print(f"{name:20} the network says: {cls(x)}")

mean = torch.tensor(MEAN).view(3, 1, 1)
std = torch.tensor(STD).view(3, 1, 1)
fig, axes = plt.subplots(1, 3, figsize=(7, 2.6))
for ax, x, t in zip(axes, (content, style, result),
                    ("content: healthy", "style: rust",
                     "result")):
    screen = (x * std + mean).clamp(0, 1)
    ax.imshow(screen.permute(1, 2, 0))
    ax.set_title(t, fontsize=8)
    ax.axis("off")
fig.tight_layout()
fig.savefig("style.png", dpi=300)
