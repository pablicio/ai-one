import torch

from leaf.decision import out_of_fold_scores, temperature
from leaf.borrowed import train_head

m = torch.load("features.pt")
(xt, yt), (xv, yv) = m["train"], m["validation"]
scores_t = out_of_fold_scores(xt, yt)
T = temperature(scores_t, yt)
head = train_head(xt, yt)
with torch.no_grad():
    pv = (head(xv) / T).softmax(dim=1)
pt = (scores_t / T).softmax(dim=1)


def coverage(p, y, threshold):
    """Fraction the app decides alone, and the accuracy."""
    conf, predicted = p.max(dim=1)
    alone = conf >= threshold
    acc = (predicted[alone] == y[alone]).float().mean()
    return alone.float().mean().item(), acc.item()


print("threshold  decides alone  accuracy on them  to the agronomist")
for threshold in (0.0, 0.5, 0.7, 0.8, 0.9, 0.95):
    c, a = coverage(pv, yv, threshold)
    print(f"{threshold:6.2f} {c:15.1%} {a:13.1%} {1 - c:16.1%}")

# the smallest threshold with which, on training, automatic is 95%
thresholds = [t / 100 for t in range(50, 100)]
threshold = next(t for t in thresholds
                 if coverage(pt, yt, t)[1] >= 0.95)
c, a = coverage(pv, yv, threshold)
print(f"\nthreshold chosen on training: {threshold:.2f}")
print(f"on validation, decides {c:.1%} alone,"
      f" with {a:.1%} accuracy")
best = max(coverage(pt, yt, t)[1] for t in thresholds)
print(f"highest accuracy on training, with any threshold:"
      f" {best:.1%}")
