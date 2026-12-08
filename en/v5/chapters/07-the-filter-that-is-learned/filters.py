import matplotlib.pyplot as plt
import torch
from torch import nn

from leaf.dataset import Leaves

# the first layer as it was drawn (same seed as training)
# and as it became after the ten epochs
torch.manual_seed(0)
before = nn.Conv2d(3, 16, 5).weight.detach()
state = torch.load("models/cnn.pt")
after = state["0.weight"]


def norm(t):
    return t.flatten(1).norm(dim=1)      # one per filter


change = norm(after - before) / norm(before)
print("how much each filter changed, as a proportion:")
print(change.numpy().round(2))

# what each filter lights up on a field rust leaf
layer = nn.Conv2d(3, 16, 5, stride=2, padding=2)
layer.load_state_dict({"weight": after,
                       "bias": state["0.bias"]})
valid = Leaves("validation")
i = next(i for i, f in enumerate(valid.rows)
         if f["truth"] == "rust"
         and f["background"] != "table")
with torch.no_grad():
    maps = torch.relu(layer(valid[i][0][None]))[0]
fig, axes = plt.subplots(2, 9, figsize=(10, 2.5))
axes[0, 0].imshow(valid.images[i].permute(1, 2, 0))
for k in range(16):
    ax = axes[(k + 1) // 9, (k + 1) % 9]
    ax.imshow(maps[k], cmap="gray")
for ax in axes.flat:
    ax.axis("off")
fig.tight_layout()
fig.savefig("mapas.png", dpi=300)
