import torch

from leaf.pocket import BACKBONES, backbone
from leaf.dataset import Leaves
from leaf.cost import multiplications, parameters
from leaf.borrowed import extract, train_head
from leaf.train import set_seed

set_seed(0, cores=4)
train, valid = Leaves("train"), Leaves("validation")
photo = torch.zeros(1, 3, 128, 128)
print("backbone         parameters  MB (float32)"
      "  multiplic.  accuracy")
for name in BACKBONES:
    net, n = backbone(name)
    xt, yt = extract(net, train)
    xv, yv = extract(net, valid)
    head = train_head(xt, yt)
    acc = (head(xv).argmax(dim=1) == yv).float().mean()
    p = parameters(net) + parameters(head)
    m = multiplications(net, photo)
    print(f"{name:16} {p:11,} {p * 4 / 1e6:13.1f}"
          f" {m / 1e6:9.0f} M {acc:7.1%}")
