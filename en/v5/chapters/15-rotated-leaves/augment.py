import torch
from torch import nn
from torchvision.transforms import v2

from leaf.dataset import Leaves
from leaf.rotated import Rotated
from leaf.networks import global_net
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

ROTATE = v2.Compose([v2.RandomHorizontalFlip(),
                     v2.RandomRotation(180)])
valid = Leaves("validation")
upright, rotated = Rotated("upright"), Rotated("rotated")
print("train        epochs  validation  upright  rotated")
for name, transform in [("no augment", None),
                        ("with rotation", ROTATE)]:
    train = Leaves("train", transform=transform)
    set_seed(0, cores=4)
    net = global_net()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(1, 31):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
        if epoch in (10, 30):
            a, b, c = (accuracy(net, batches(d, 256))
                       for d in (valid, upright, rotated))
            print(f"{name:12} {epoch:6} {a:10.1%} {b:6.1%}"
                  f" {c:7.1%}")
    torch.save(net.state_dict(), f"{name.split()[0]}.pt")
