import torch
from torch.utils.data import TensorDataset

from leaf.dataset import Leaves
from leaf.borrowed import extract, extractor, train_head
from leaf.train import set_seed

set_seed(0, cores=4)
xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
resnet = extractor()
valid = Leaves("validation")
x = torch.stack([valid[i][0] for i in range(len(valid))])
rng = torch.Generator().manual_seed(36)


def shuffle(x, g):
    """Cut each photo into g × g pieces and shuffle them."""
    n, c, h, w = x.shape
    p = h // g
    pieces = x.unfold(2, p, p).unfold(3, p, p)   # N×C×g×g×p×p
    pieces = pieces.reshape(n, c, g * g, p, p)
    order = torch.randperm(g * g, generator=rng)
    pieces = pieces[:, :, order].reshape(n, c, g, g, p, p)
    pieces = pieces.permute(0, 1, 2, 4, 3, 5)
    return pieces.reshape(n, c, h, w)


print("grid    piece    accuracy")
for g in (1, 2, 4, 8, 16):
    f, _ = extract(resnet, TensorDataset(shuffle(x, g),
                                         valid.labels))
    acc = (head(f).argmax(dim=1) == valid.labels).float()
    print(f"{g:2}×{g:<2} {128 // g:5} px {acc.mean():8.1%}")
