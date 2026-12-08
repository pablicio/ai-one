import copy

import torch

from leaf.dataset import CLASSES, Leaves
from leaf.resnet import small_resnet
from leaf.train import batches

valid = Leaves("validation")
net = small_resnet(3)
net.load_state_dict(torch.load("resnet_bn.pt"))
saved = copy.deepcopy(net.state_dict())
x, y = valid[7]
neighbors, _ = next(iter(batches(valid, 64)))
batch = torch.cat([x[None], neighbors[1:]])   # the photo plus 63


@torch.no_grad()
def answer(input):
    """The class and the probability given to the first photo."""
    p = torch.softmax(net(input), dim=1)[0]
    return f"{CLASSES[p.argmax()]} {p.max():.0%}"


print("photo 7, true class:", CLASSES[y])
for mode in ("train", "eval"):
    getattr(net, mode)()
    print(f"{mode:6} alone: {answer(x[None]):17}"
          f" in batch of 64: {answer(batch)}")
    net.load_state_dict(saved)     # later you see why


@torch.no_grad()
def hits(size):
    correct = 0
    for xs, ys in batches(valid, size):
        correct += (net(xs).argmax(dim=1) == ys).sum().item()
    return correct / len(valid)


net.eval()
print(f"eval, any batch size: {hits(64):.1%}")
net.train()
for size in (1, 8, 64):
    n = hits(size)
    print(f"train, batches of {size:2}: {n:.1%}")
