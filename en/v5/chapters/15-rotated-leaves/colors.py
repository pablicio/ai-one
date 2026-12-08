import torch
from torch import nn
from torchvision.transforms import v2

from leaf.dataset import CLASSES, Leaves
from leaf.networks import global_net
from leaf.train import set_seed, batches, predict
from leaf.train import train_epoch

HEALTHY, RUST, SUN = (CLASSES.index(c)
                      for c in ("healthy", "rust", "sunscald"))
AUGS = [("light", v2.ColorJitter(0.3, 0.3, 0.2, 0.02), None),
        ("hue", v2.ColorJitter(hue=0.5), None),
        ("gray", v2.Grayscale(3), v2.Grayscale(3))]
print("augment  validation  rust  sunscald  sunscald → healthy")
for name, on_train, on_valid in AUGS:
    train = Leaves("train", transform=on_train)
    valid = Leaves("validation", transform=on_valid)
    set_seed(0, cores=4)
    net = global_net()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for _ in range(30):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
    predicted, true = predict(net, batches(valid, 256))
    hit = (predicted == true).float()
    rust = hit[true == RUST].mean()
    sun = hit[true == SUN].mean()
    swaps = ((true == SUN) & (predicted == HEALTHY)).sum()
    print(f"{name:7} {hit.mean():10.1%} {rust:9.0%}"
          f" {sun:4.0%} {swaps:5} of {(true == SUN).sum()}")
