"""ImageNet's ResNet-18, as an extractor."""
import torch
from torch import nn
from torchvision.models import ResNet18_Weights, resnet18

from leaf.dataset import STD, MEAN
from leaf.train import batches

# the statistics of ImageNet's photos, those of the network's training
IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def channel(values):
    return torch.tensor(values).view(1, 3, 1, 1)


class Renormalize(nn.Module):
    """Swap the leaves' normalization for ImageNet's."""

    def __init__(self):
        super().__init__()
        scale = channel(STD) / channel(IMAGENET_STD)
        shift = (channel(MEAN) - channel(IMAGENET_MEAN)) \
            / channel(IMAGENET_STD)
        self.register_buffer("scale", scale)
        self.register_buffer("shift", shift)

    def forward(self, x):
        return x * self.scale + self.shift


def extractor():
    """ResNet-18 without the final layer: photo → 512 numbers."""
    net = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
    net.fc = nn.Identity()
    return nn.Sequential(Renormalize(), net).eval()


@torch.no_grad()
def extract(net, data):
    """The feature matrix: one row per photo."""
    rows, labels = [], []
    for x, y in batches(data, 128):
        rows.append(net(x))
        labels.append(y)
    return torch.cat(rows), torch.cat(labels)


def train_head(x, y, steps=300, seed=0):
    """A dense layer on top of the features."""
    torch.manual_seed(seed)
    head = nn.Linear(x.shape[1], 6)
    optimizer = torch.optim.Adam(head.parameters(), lr=1e-3)
    for _ in range(steps):
        optimizer.zero_grad()
        nn.functional.cross_entropy(head(x), y).backward()
        optimizer.step()
    return head
