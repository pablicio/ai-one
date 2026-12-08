import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

from reader.calibrate import calibration_error, by_bin
from reader.calibrate import temperature
from reader.load import reader
from reader.data import CardBoxes

valid = CardBoxes("validation")
with torch.no_grad():
    logits = reader()(valid.images)
y = valid.labels

# thirty cards fit the temperature, thirty check
cards = list(dict.fromkeys(o[0] for o in valid.origin))
fit = torch.tensor([o[0] in cards[:30]
                    for o in valid.origin])
check = ~fit

t = temperature(logits[fit], y[fit])
print(f"temperature: {t:.3f}")
print(f"\n{'check':11} {'accuracy':>8}"
      f" {'loss':>7} {'ECE':>6}")
fig, ax = plt.subplots(figsize=(4.5, 4.5))
ax.plot([0, 1], [0, 1], color="gray", linestyle=":")
versions = [("no scaling", logits),
            ("with scaling", logits / t)]
for name, z in versions:
    z, target = z[check], y[check]
    p = z.softmax(dim=1)
    accuracy = (p.argmax(dim=1) == target).float().mean()
    loss = F.cross_entropy(z, target)
    ece = calibration_error(p, target)
    print(f"{name:11} {accuracy:8.2%} {loss:7.4f} {ece:6.2%}")
    bins = by_bin(p, target)
    ax.plot([f[3] for f in bins], [f[4] for f in bins],
            marker="o", label=name)
ax.set_xlabel("network confidence")
ax.set_ylabel("true accuracy")
ax.legend()
fig.tight_layout()
fig.savefig("calibracao.png", dpi=400)

print()
for i, o in enumerate(valid.origin):
    if (o[0], o[1], o[2]) in [(38_259, 1, 1), (31_877, 8, 1)]:
        before = logits[i].softmax(dim=0).max()
        after = (logits[i] / t).softmax(dim=0).max()
        print(f"application {o[0]}, question {o[1] + 1}:"
              f" {before:.1%} -> {after:.1%}")
