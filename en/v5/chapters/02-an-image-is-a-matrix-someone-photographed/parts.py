from collections import Counter

from leaf.dataset import CLASSES, split, table

photos = table()
parts = {"train": [], "validation": [], "test": []}
for f in photos:
    parts[split(f["farm"])].append(f)

print(f"{'':10} {'farms':>8} {'leaves':>6} {'photos':>5}  "
      + " ".join(f"{c[:5]:>5}" for c in CLASSES))
for name, rows in parts.items():
    farms = {f["farm"] for f in rows}
    leaves = {f["leaf"] for f in rows}
    count = Counter(f["label"] for f in rows)
    print(f"{name:10} {len(farms):8} {len(leaves):6}"
          f" {len(rows):5}  "
          + " ".join(f"{count[c]:5}" for c in CLASSES))

# no leaf and no farm in two splits
for key, noun in (("leaf", "leaves"), ("farm", "farms")):
    groups = [{f[key] for f in p} for p in parts.values()]
    a, b, c = groups
    shared = (a & b) | (a & c) | (b & c)
    print(f"{noun} in more than one split: {len(shared)}")
