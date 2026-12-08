import torch
from torch.utils.data import TensorDataset

from leaf.borrowed import extract, extractor
from leaf.siamese import Projection, distances, halo_photos
from leaf.train import set_seed

set_seed(0, cores=4)
m = torch.load("features.pt")
(xt, yt), (xv, yv) = m["train"], m["validation"]
x_aur = halo_photos()
f_aur, _ = extract(extractor(),
                   TensorDataset(x_aur, torch.zeros(60).long()))
projection = Projection()
projection.load_state_dict(torch.load("projection.pt"))
projection.eval()
NEW = 6                                  # the seventh class


def unit(f):
    return torch.nn.functional.normalize(f, dim=1)


REPRESENTATIONS = {"ResNet features": unit,
                   "triplet-loss projection": projection}
test = torch.cat([xv, f_aur[8:]])        # 449 known + 52
y_test = torch.cat([yv, torch.full((52,), NEW)])
print("representation              photos  halo blight"
      "  known")
for name, rep in REPRESENTATIONS.items():
    with torch.no_grad():
        zt, z_test = rep(xt), rep(test)
        z_aur = rep(f_aur[:8])            # the 8 support ones
    for k in (1, 5, 8):
        prototypes = torch.stack(
            [zt[yt == c].mean(dim=0) for c in range(6)]
            + [z_aur[:k].mean(dim=0)])    # mean of k photos
        d = distances(z_test, prototypes)
        predicted = d.argmin(dim=1)
        is_new = y_test == NEW
        new = (predicted[is_new] == NEW).float().mean()
        right = predicted[~is_new] == y_test[~is_new]
        old = right.float().mean()
        print(f"{name:27} {k:4} {new:10.1%} {old:11.1%}")
