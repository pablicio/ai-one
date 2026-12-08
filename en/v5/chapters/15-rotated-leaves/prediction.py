import torch

from leaf.rotated import Rotated
from leaf.networks import global_net
from leaf.train import batches

net = global_net()
net.load_state_dict(torch.load("no.pt"))
net.eval()


@torch.no_grad()
def eight_times(x):
    """The mean of the probabilities on the 8 symmetries."""
    total = 0
    for flipped in (x, x.flip(3)):
        for k in range(4):         # 0, 90, 180 and 270 degrees
            rotated = torch.rot90(flipped, k, dims=(2, 3))
            total = total + torch.softmax(net(rotated), dim=1)
    return total / 8


for which in ("upright", "rotated"):
    data = Rotated(which)
    one = eight = 0
    for x, y in batches(data, 100):
        with torch.no_grad():
            one += (net(x).argmax(dim=1) == y).sum().item()
        eight += (eight_times(x).argmax(dim=1) == y).sum().item()
    print(f"{which:8}  one pass: {one / len(data):.1%}"
          f"  eight passes: {eight / len(data):.1%}")
