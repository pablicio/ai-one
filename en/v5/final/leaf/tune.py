"""Fine-tuning of ResNet-18: rates by layer and the probe."""
import torch
from torch import nn

from leaf.borrowed import IMAGENET_STD, IMAGENET_MEAN
from leaf.borrowed import channel, extractor, train_head
from mnist import load


def assemble():
    """The extractor with chapter 16's head already trained."""
    x, y = torch.load("features.pt")["train"]
    net = extractor()
    net[1].fc = train_head(x, y)
    return net


def by_layers(r, rates):
    """One optimizer group per stage, with its rate."""
    entry = [*r.conv1.parameters(), *r.bn1.parameters()]
    stages = [entry + [*r.layer1.parameters()],
              r.layer2.parameters(), r.layer3.parameters(),
              r.layer4.parameters(), r.fc.parameters()]
    return [{"params": p, "lr": t}
            for p, t in zip(stages, rates)]


def _digits(n=3000):
    """MNIST digits at 64 px, in three channels."""
    images, labels = load("train")
    x = torch.from_numpy(images[:n].copy()).float() / 255
    x = nn.functional.interpolate(x[:, None], size=64,
                                  mode="bilinear")
    x = x.repeat(1, 3, 1, 1)
    x = (x - channel(IMAGENET_MEAN)) / channel(IMAGENET_STD)
    y = torch.from_numpy(labels[:n].astype("int64"))
    return x, y


@torch.no_grad()
def probe(resnet):
    """Accuracy of a dense layer on the resnet's features
    on digits: how much of what it saw still serves."""
    x, y = _digits()
    fc, resnet.fc = resnet.fc, nn.Identity()
    resnet.eval()
    f = torch.cat([resnet(x[i:i + 500])
                   for i in range(0, 3000, 500)])
    resnet.fc = fc
    torch.manual_seed(0)
    dense = nn.Linear(512, 10)
    optimizer = torch.optim.Adam(dense.parameters(), lr=1e-3)
    with torch.enable_grad():
        for _ in range(300):
            optimizer.zero_grad()
            scores = dense(f[:2000])
            loss = nn.CrossEntropyLoss()(scores, y[:2000])
            loss.backward()
            optimizer.step()
    right = dense(f[2000:]).argmax(dim=1) == y[2000:]
    return right.float().mean().item()
