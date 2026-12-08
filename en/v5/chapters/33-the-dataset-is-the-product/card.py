import hashlib
from collections import Counter

from leaf.dataset import CLASSES, FOLDER, split, table


def digest(data):
    """The first 12 digits of the SHA-256 of some bytes."""
    return hashlib.sha256(data).hexdigest()[:12]


rows = table()
photos = sorted((FOLDER / "photos").glob("*.jpg"))
all_of_them = hashlib.sha256()
for f in photos:                    # one version for the 2,980
    all_of_them.update(f.read_bytes())
print(f"photos/      {len(photos)} files, version"
      f" {all_of_them.hexdigest()[:12]}")
for name in ("photos.csv", "boxes.csv", "review.csv"):
    version = digest((FOLDER / name).read_bytes())
    print(f"{name:12} version {version}")
parts = Counter(split(f["farm"]) for f in rows)
lst = ", ".join(f"{p} {n}" for p, n in parts.items())
print("\nsplits:", lst)
total = Counter(f["label"] for f in rows)
table_bg = Counter(f["label"] for f in rows
                   if f["background"] == "table")
print("\nlabel          photos  on the blue table")
for c in CLASSES:
    print(f"{c:14} {total[c]:6} {table_bg[c]:13}")
