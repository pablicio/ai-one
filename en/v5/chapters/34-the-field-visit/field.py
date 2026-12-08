import torch

from leaf.dataset import Leaves
from leaf.borrowed import extract, extractor, train_head
from leaf.train import set_seed

set_seed(0, cores=4)
xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
test = Leaves("test")        # opened for the first time
xs, ys = extract(extractor(), test)
with torch.no_grad():
    correct = (head(xs).argmax(dim=1) == ys).float()
farms = [f["farm"] for f in test.rows]
names = sorted(set(farms))
print(f"test: {len(ys)} photos from {len(names)} farms;"
      f" accuracy {correct.mean():.1%}")
by_farm = []
for name in names:
    of_it = torch.tensor([f == name for f in farms])
    acc = correct[of_it].mean()
    by_farm.append(acc)
    print(f"  {name}: {of_it.sum():3} photos, {acc:.1%}")
by_farm = torch.stack(by_farm)

rng = torch.Generator().manual_seed(34)
B = 5000
photos = torch.randint(len(correct), (B, len(correct)),
                       generator=rng)
by_photo = correct[photos].mean(dim=1)         # draw photos
idx = torch.randint(len(names), (B, len(names)),
                    generator=rng)
by_farm_b = by_farm[idx].mean(dim=1)      # draw farms
twelve = torch.randint(len(names), (B, 12), generator=rng)
twelve = by_farm[twelve].mean(dim=1)       # 12 with replacement
for name, samples in (("drawing photos", by_photo),
                      ("drawing farms", by_farm_b),
                      ("12 farms from the exporter", twelve)):
    ends = torch.tensor([0.025, 0.975])
    low, high = samples.quantile(ends)
    print(f"95% {name:27} {low:.1%} to {high:.1%}")

std = by_farm.std()
for margin in (0.03, 0.02, 0.01):
    n = (1.96 * std / margin) ** 2
    print(f"farms for ±{margin:.0%}: {n.ceil():.0f}")
