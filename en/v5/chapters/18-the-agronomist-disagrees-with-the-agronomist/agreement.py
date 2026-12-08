import csv

import numpy as np
from sklearn.metrics import cohen_kappa_score

from leaf.dataset import CLASSES, FOLDER

with open(FOLDER / "review.csv", encoding="utf-8") as f:
    review = list(csv.DictReader(f))


def matrix(a, b):
    """Pairs of labels: row = a's, column = b's."""
    m = np.zeros((6, 6), dtype=int)
    for row in review:
        i, j = CLASSES.index(row[a]), CLASSES.index(row[b])
        m[i, j] += 1
    return m


def kappa(m):
    """Cohen's kappa from the agreement matrix."""
    n = m.sum()
    observed = np.trace(m) / n
    expected = (m.sum(axis=1) @ m.sum(axis=0)) / n ** 2
    return observed, expected, (observed - expected) / (
        1 - expected)


m = matrix("edson_2026", "edson_2027")
print("Dr. Edson 2026 (rows) against 2027 (columns):")
print("          " + " ".join(f"{c[:5]:>5}" for c in CLASSES))
for c, row in zip(CLASSES, m):
    print(f"{c[:9]:9} " + " ".join(f"{v:5}" for v in row))
NAMES = {"edson_2026": "Edson 2026",
         "edson_2027": "Edson 2027", "bia": "Bia"}
PAIRS = [("edson_2026", "edson_2027"), ("edson_2027", "bia"),
         ("edson_2026", "bia")]
print()
print("pair                       p_o    p_e  kappa  sklearn")
for a, b in PAIRS:
    po, pe, k = kappa(matrix(a, b))
    checked = cohen_kappa_score([x[a] for x in review],
                                [x[b] for x in review])
    pair = f"{NAMES[a]} × {NAMES[b]}"
    print(f"{pair:24} {po:6.3f} {pe:6.3f} {k:6.3f}"
          f" {checked:8.3f}")
