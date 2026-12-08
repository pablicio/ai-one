import numpy as np
import torch
from PIL import Image
from torch.utils.data import TensorDataset

from data.camera import photograph
from data.drawing import draw
from data.generate_dataset import LEAVES
from leaf.dataset import CLASSES, Leaves
from leaf.decision import out_of_fold_scores, temperature
from leaf.borrowed import extract, extractor, train_head
from leaf.quality import check, tensors
from leaf.train import set_seed

set_seed(0, cores=4)
s = np.random.default_rng(915)      # September 15
TYPES = [c for c, n in LEAVES.items() for _ in range(n)]
photos, truth, spin = [], [], []
for f in range(12):                 # 12 farms, 50 leaves
    for n in range(50):
        kind = "halo-blight" if s.random() < 0.02 else \
            str(s.choice(TYPES))
        drawing = draw(915_000 + 100 * f + n, kind,
                       s.uniform(0.4, 1.4))
        spin.append(s.uniform(-180, 180))
        background = str(s.choice(["soil", "litter"]))
        photo, _, _, _ = photograph(
            drawing, s, background, angle=spin[-1],
            scale=s.uniform(0.85, 1.1),
            shift=s.uniform(-10, 10, 2),
            light=s.uniform(0.6, 1.2))
        img = Image.fromarray(photo)
        img = img.resize((128, 128), Image.BOX)
        photos.append(np.array(img))
        truth.append(kind)

xt, yt = torch.load("features.pt")["train"]
T = temperature(out_of_fold_scores(xt, yt), yt)
head = train_head(xt, yt)
resnet = extractor()
day = TensorDataset(tensors(photos), torch.zeros(600).long())
f_day, _ = extract(resnet, day)
f_val, _ = extract(resnet, Leaves("validation"))
unit = torch.nn.functional.normalize
train_u = unit(xt, dim=1)
similarity = unit(f_day, dim=1) @ train_u.T
similarity = similarity.max(dim=1).values
normal = (unit(f_val, dim=1) @ train_u.T).max(dim=1).values
sim_thr = normal.quantile(0.01)      # as in chapter 29
with torch.no_grad():
    p = (head(f_day) / T).softmax(dim=1)
conf, predicted = p.max(dim=1)
name = [CLASSES[i] for i in predicted]
correct = torch.tensor([a == b for a, b in zip(name, truth)])
known = torch.tensor([v != "halo-blight" for v in truth])
print(f"network accuracy on the 600 leaves:"
      f" {correct.float().mean():.1%} (forecast: 86.8% to 90.1%)")
print(f"without the {(~known).sum()} halo blights:"
      f" {correct[known].float().mean():.1%}")

reject = torch.tensor([check(f) is not None for f in photos])
strange = (similarity < sim_thr) & ~reject
doubt = (conf < 0.93) & ~reject & ~strange
alone = ~reject & ~strange & ~doubt
print(f"\nrejected by the filter: {reject.sum()};"
      f" strange: {strange.sum()};"
      f" to the agronomist: {doubt.sum()}")
print(f"decided alone: {alone.sum()}, accuracy"
      f" {correct[alone].float().mean():.1%}")
aur = ~known
print(f"halo blight: {aur.sum()}; to the agronomist or strange:"
      f" {(aur & (doubt | strange | reject)).sum()};"
      f" decided alone: {(aur & alone).sum()}")

upright = torch.tensor([abs(g) <= 30 for g in spin])
for group_name, group in (("almost upright leaves", upright),
                          ("tipped leaves", ~upright)):
    print(f"{group_name:22} {group.sum():3}: decided alone"
          f" {alone[group].float().mean():.0%},"
          f" network accuracy {correct[group].float().mean():.1%}")
