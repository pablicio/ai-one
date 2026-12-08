import matplotlib.pyplot as plt
import torch

from leaf.train import batches
from leaf.unet import Masks, UNet

SCALE = [0, 1, 3, 6, 12, 25, 50]    # % of the diagrammatic scale


def severity(m):
    """Fraction of the leaf covered by lesion, photo by photo."""
    lesion = (m == 2).flatten(1).sum(dim=1).float()
    leaf = (m > 0).flatten(1).sum(dim=1).float()
    return 100 * lesion / leaf


def score(s):
    """The scale drawing nearest each severity."""
    scale = torch.tensor(SCALE, dtype=torch.float)
    return (s[:, None] - scale).abs().argmin(dim=1)


valid = Masks("validation")
net = UNet()
net.load_state_dict(torch.load("unet.pt"))
net.eval()
with torch.no_grad():
    predicted = torch.cat([net(x).argmax(dim=1)
                           for x, _ in batches(valid, 32)])
true = severity(valid.masks)
computed = severity(predicted)
error = (computed - true).abs()
print(f"mean severity: true {true.mean():.2f}%,"
      f" computed {computed.mean():.2f}%")
print(f"mean error: {error.mean():.2f} points;"
      f" largest error: {error.max():.2f} points")
same = (score(true) == score(computed)).float().mean()
neighbor = ((score(true) - score(computed)).abs() <= 1).float()
print(f"same scale score: {same:.1%};"
      f" at most one away: {neighbor.mean():.1%}")

fig, ax = plt.subplots(figsize=(4.2, 4))
ax.scatter(true, computed, s=8)
lim = max(true.max(), computed.max()).item() * 1.05
ax.plot([0, lim], [0, lim], color="gray", ls="--")
ax.set_xlabel("true severity (%)")
ax.set_ylabel("severity from the U-Net (%)")
fig.tight_layout()
fig.savefig("severity.png", dpi=400)
