"""The same leaves photographed upright and at any angle."""
import csv
from pathlib import Path

import numpy as np
from PIL import Image

from data.camera import photograph
from data.drawing import draw
from data.generate_dataset import LEAVES

DEST = Path("data/rotated")
s = np.random.default_rng(15)
classes = [c for c, n in LEAVES.items() for _ in range(n // 5)]
rows = []
for folder in ("upright", "rotated"):
    (DEST / folder).mkdir(parents=True, exist_ok=True)
for n, truth in enumerate(classes, 1):
    drawing = draw(15_000 + n, truth, s.uniform(0.4, 1.4))
    lab = s.random() < (0.8 if truth == "rust" else 0.08)
    bg = "table"
    if not lab:
        bg = str(s.choice(["soil", "litter"]))
    camera = dict(scale=s.uniform(0.85, 1.1),
                  shift=s.uniform(-10, 10, 2),
                  light=1.05 if lab else s.uniform(0.8, 1.15))
    angles = {"upright": s.uniform(-15, 15),
              "rotated": s.uniform(-180, 180)}
    noise = int(s.integers(1_000_000))
    for folder, angle in angles.items():
        photo, _, _, (tip, petiole) = photograph(
            drawing, np.random.default_rng(noise), bg,
            angle=angle, **camera)
        Image.fromarray(photo).save(
            DEST / folder / f"{n:04d}.jpg", quality=90)
        rows.append([n, folder, truth, bg,
                     round(angle, 1), *np.round(tip, 1),
                     *np.round(petiole, 1)])
with open(DEST / "rotated.csv", "w", newline="",
          encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["photo", "folder", "truth", "background", "angle",
                "tip_x", "tip_y", "petiole_x",
                "petiole_y"])
    w.writerows(rows)
print(f"{len(classes)} leaves, {len(rows)} photos"
      f" in {DEST}")
