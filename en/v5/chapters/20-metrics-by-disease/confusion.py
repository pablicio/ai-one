import torch
from sklearn.metrics import classification_report

from leaf.dataset import CLASSES
from leaf.borrowed import train_head

matrices = torch.load("features.pt")
xt, yt = matrices["train"]
xv, yv = matrices["validation"]
predicted = train_head(xt, yt)(xv).argmax(dim=1)

M = torch.zeros(6, 6, dtype=torch.long)    # row: true
M.index_put_((yv, predicted), torch.ones_like(yv),
             accumulate=True)
header = " ".join(f"{c[:5]:>5}" for c in CLASSES)
print("true \\ pred     " + header)
for c, row in zip(CLASSES, M):
    print(f"{c:16} " + " ".join(f"{v:5}" for v in row))

hits = M.diagonal().float()
precision = hits / M.sum(dim=0)            # by column
recall = hits / M.sum(dim=1)               # by row
f1 = 2 * precision * recall / (precision + recall)
print("\nclass           precision     recall     F1  photos")
for i, c in enumerate(CLASSES):
    print(f"{c:15} {precision[i]:9.3f} {recall[i]:10.3f}"
          f" {f1[i]:6.3f} {M[i].sum():6}")
print(f"{'macro':15} {precision.mean():9.3f}"
      f" {recall.mean():10.3f} {f1.mean():6.3f}")
print(f"micro (= accuracy): {hits.sum() / M.sum():.3f}")
print()
print(classification_report(yv, predicted, target_names=CLASSES,
                            digits=3))
