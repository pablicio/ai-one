import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.cost import multiplications, parameters
from leaf.networks import vgg
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")
x = torch.zeros(1, 3, 128, 128)
print(f"{'convolutions':>12} {'parameters':>11}"
      f" {'multiplic.':>12} {'loss':>6} {'validation':>10}")
for n in (1, 2, 3):
    set_seed(0, cores=4)
    net = vgg(n)
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(10):
        loss = train_epoch(net, loader, optimizer,
                           nn.CrossEntropyLoss())
    print(f"{4 * n:11} {parameters(net):11,}"
          f" {multiplications(net, x):12,} {loss:6.3f}"
          f" {accuracy(net, batches(valid, 256)):9.1%}")
