import matplotlib.pyplot as plt
import torch

from leaf.decision import ece, out_of_fold_scores, temperature
from leaf.borrowed import train_head

m = torch.load("features.pt")
(xt, yt), (xv, yv) = m["train"], m["validation"]
T = temperature(out_of_fold_scores(xt, yt), yt)   # train only
head = train_head(xt, yt)
with torch.no_grad():
    scores = head(xv)
before = scores.softmax(dim=1)
after = (scores / T).softmax(dim=1)
VERSIONS = (("no adjustment", before), ("with temperature", after))
print(f"temperature chosen on training: {T:.2f}")
for name, p in VERSIONS:
    conf = p.max(dim=1).values.mean()
    print(f"{name:16} mean confidence {conf:.3f};"
          f" ECE {ece(p, yv):.3f}")
acc = (scores.argmax(dim=1) == yv).float().mean()
print(f"accuracy (the same on both): {acc:.3f}")

fig, ax = plt.subplots(figsize=(4.2, 4))
for name, p in VERSIONS:
    conf, predicted = p.max(dim=1)
    correct = (predicted == yv).float()
    xs, ys = [], []
    for i in range(10):
        inside = (conf > i / 10) & (conf <= (i + 1) / 10)
        if inside.sum() >= 5:
            xs.append(conf[inside].mean())
            ys.append(correct[inside].mean())
    ax.plot(xs, ys, marker="o", label=name)
ax.plot([0, 1], [0, 1], color="gray", ls="--")
ax.set_xlabel("mean confidence of the band")
ax.set_ylabel("accuracy in the band")
ax.legend()
fig.tight_layout()
fig.savefig("calibration.png", dpi=400)
