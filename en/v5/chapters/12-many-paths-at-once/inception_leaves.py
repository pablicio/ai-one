import csv

import numpy as np
import torch
from torch import nn

from leaf.dataset import FOLDER, Leaves
from leaf.cost import multiplications, parameters
from leaf.networks import inception_net, vgg
from leaf.train import set_seed, batches, predict
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")

# typical size of each photo's lesions, in 128-pixel pixels
sides = {}
with open(FOLDER / "boxes.csv", encoding="utf-8") as f:
    for c in csv.DictReader(f):
        side = min(int(c["x1"]) - int(c["x0"]),
                   int(c["y1"]) - int(c["y0"])) / 2
        sides.setdefault(c["photo"], []).append(side)
size = np.array([np.median(sides.get(f["photo"], [np.nan]))
                 for f in valid.rows])
limits = np.nanquantile(size, [1 / 3, 2 / 3])
bands = {"small": size <= limits[0],
         "medium": (size > limits[0])
         & (size <= limits[1]),
         "large": size > limits[1]}
print(f"small lesions: up to {limits[0]:.1f} pixels;"
      f" large: above {limits[1]:.1f}")

x = torch.zeros(1, 3, 128, 128)
print(f"{'':10} {'params':>7} {'mult.':>6} {'valid.':>7}"
      + "".join(f" {k:>8}" for k in bands))
for name, constructor in [("VGG", lambda: vgg(1)),
                          ("Inception", inception_net)]:
    set_seed(0, cores=4)
    net = constructor()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(10):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
    predicted, true = predict(net, batches(valid, 256))
    right = (predicted == true).numpy()
    mult = multiplications(net, x) / 1e6          # in millions
    print(f"{name:10} {parameters(net):7,} {mult:6.1f}"
          f" {right.mean():7.1%}"
          + "".join(f" {right[m].mean():8.1%}"
                    for m in bands.values()))
