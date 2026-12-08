import matplotlib.pyplot as plt
import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.train import accuracy, batches

mlp = nn.Sequential(nn.Flatten(),
                    nn.Linear(3 * 128 * 128, 256), nn.ReLU(),
                    nn.Linear(256, 6))
mlp.load_state_dict(torch.load("models/mlp.pt"))
valid = Leaves("validation")
originals = valid.images.clone()

print("shift      accuracy")
fig, axes = plt.subplots(1, 4, figsize=(9, 2.5))
for k, d in enumerate([0, 2, 4, 8, 16, 32]):
    # push the photos d pixels to the right
    valid.images = torch.roll(originals, d, dims=3)
    acc = accuracy(mlp, batches(valid, 256))
    print(f"{d:6} pixels  {acc:6.1%}")
    if d in (0, 8, 16, 32):
        ax = axes[[0, 8, 16, 32].index(d)]
        ax.imshow(valid.images[4].permute(1, 2, 0))
        ax.set_title(f"{d} pixels")
        ax.axis("off")
fig.tight_layout()
fig.savefig("desloca.png", dpi=300)

# the first neuron looks at each pixel with its own weight
weights = mlp[1].weight[0].detach().reshape(3, 128, 128)
mapa = weights.abs().sum(dim=0)
fig, ax = plt.subplots(figsize=(3, 3))
ax.imshow(mapa, cmap="magma")
ax.axis("off")
fig.tight_layout()
fig.savefig("pesos_mlp.png", dpi=500)
