import torch
from torch import nn

from leaf.dataset import STD, MEAN, Leaves
from leaf.resnet import small_resnet
from leaf.train import accuracy, set_seed, batches

set_seed(0, cores=4)
train, valid = Leaves("train"), Leaves("validation")
mean = torch.tensor(MEAN).view(1, 3, 1, 1)
std = torch.tensor(STD).view(1, 3, 1, 1)


def darken(x):
    """The photo at 35% of the light, normalized again."""
    return ((x * std + mean) * 0.35 - mean) / std


def load():
    net = small_resnet(3)
    net.load_state_dict(torch.load("resnet_bn.pt"))
    return net


@torch.no_grad()
def run(net, data, change=None, accumulate=False):
    """Photos in training mode: only the statistics change."""
    for layer in net.modules():
        if accumulate and isinstance(layer, nn.BatchNorm2d):
            layer.reset_running_stats()
            layer.momentum = None   # simple mean of the batches
    net.train()
    for x, _ in batches(data, 64):
        net(change(x) if change else x)


def measure(net):
    return f"{accuracy(net, batches(valid, 256)):.1%}"


print("as it left training:    ", measure(load()))
net = load()
run(net, valid, change=darken)
print("after dark photos:      ", measure(net))
net = load()
run(net, train, accumulate=True)
print("reestimated on training:", measure(net))
