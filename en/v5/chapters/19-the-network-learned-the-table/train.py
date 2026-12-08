import torch
from torch import nn
from torchvision.transforms import v2

from leaf.dataset import Leaves
from leaf.backgrounds import SwappedBackground
from leaf.networks import global_net
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

HUE = v2.ColorJitter(hue=0.5)
NETS = [("usual", Leaves("train")),
        ("hue", Leaves("train", transform=HUE)),
        ("hue_bg",
         SwappedBackground("train", transform=HUE))]
valid = Leaves("validation")
for name, train in NETS:
    set_seed(0, cores=4)
    net = global_net()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for _ in range(30):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
    acc = accuracy(net, batches(valid, 256))
    print(f"{name:13} validation {acc:.1%}")
    torch.save(net.state_dict(), f"{name}.pt")
