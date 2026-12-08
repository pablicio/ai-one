import matplotlib.pyplot as plt
import torch

from reader.load import reader
from reader.data import CardBoxes
from reader.decide import decide

valid = CardBoxes("validation")
with torch.no_grad():
    logits = reader()(valid.images)

# the thirty cards that did not choose the temperature
cards = list(dict.fromkeys(o[0] for o in valid.origin))
check = torch.tensor([o[0] in cards[30:]
                      for o in valid.origin])
logits, y = logits[check], valid.labels[check]

print(f"{'threshold':>9} {'reads':>6} {'reviews':>8}"
      f" {'counted errors':>15} {'expected':>10}")
for lim in [0, 0.5, 0.8, 0.9, 0.95, 0.99, 0.995, 0.999]:
    reading, confidence, reads = decide(logits, lim)
    counted = (reading[reads] != y[reads]).sum()
    expected = (1 - confidence[reads]).sum()
    reviews = int((~reads).sum())
    print(f"{lim:9.3f} {reads.float().mean():6.1%} {reviews:8}"
          f" {counted:15} {expected:10.1f}")

# the whole curve: coverage against error among those read
reading, confidence, _ = decide(logits, 0)
order = confidence.argsort(descending=True)
error = (reading[order] != y[order]).float()
k = torch.arange(1, len(y) + 1)
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.plot(k / len(y), error.cumsum(0) / k, label="counted")
ax.plot(k / len(y), (1 - confidence[order]).cumsum(0) / k,
        linestyle="--", label="expected")
ax.set_xlabel("fraction of the boxes the network reads alone")
ax.set_ylabel("error among those read")
ax.legend()
fig.tight_layout()
fig.savefig("cobertura.png", dpi=300)
