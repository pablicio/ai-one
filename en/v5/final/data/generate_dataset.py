"""Folha Clara's leaf photos, from 2025 to 2027."""
import csv
from pathlib import Path

import numpy as np
from PIL import Image

from data.camera import photograph
from data.drawing import draw

SEED = 2027
DEST = Path("data/raw")
LEAVES = {"healthy": 560, "rust": 460, "cercospora": 340,
          "leaf-miner": 120, "phoma": 240, "sunscald": 280}
CITIES = ["Holualoa", "Captain Cook",
          "Kealakekua", "Kainaliu", "Hōnaunau", "Hawi",
          "Pahala", "Naʻalehu"]
FARMS = 40
# what each class is confused with, for whoever labels
SIMILAR = {"healthy": "sunscald", "rust": "sunscald",
           "sunscald": "rust", "cercospora": "phoma",
           "phoma": "cercospora", "leaf-miner": "phoma"}


def label(s, truth, intensity, care):
    """A human label: errs more when there is little disease."""
    error = (0.02 + 0.12 * (intensity < 0.6)) / care
    return SIMILAR[truth] if s.random() < error else truth


def generate():
    s = np.random.default_rng(SEED)
    for folder in ("photos", "masks", "lesions"):
        (DEST / folder).mkdir(parents=True, exist_ok=True)
    tones = s.uniform(0.94, 1.06, (FARMS, 3))   # phones
    city = s.integers(len(CITIES), size=FARMS)
    classes = [c for c, n in LEAVES.items() for _ in range(n)]
    s.shuffle(classes)
    photos, boxes, review = [], [], []
    n = 0
    for leaf_i, truth in enumerate(classes, 1):
        farm = int(s.integers(FARMS))
        intensity = s.uniform(0.4, 1.4)
        lab_label = label(s, truth, intensity, care=1.0)
        p_lab = 0.8 if truth == "rust" else 0.08
        lab = s.random() < p_lab              # in the lab
        seed = SEED * 10_000 + leaf_i
        drawing = draw(seed, truth, intensity)
        for _ in range(1 + (s.random() < 0.5)):
            n += 1
            kind = "table"
            if not lab:
                kind = s.choice(["soil", "litter"])
            photo, mask, ids, (tip, petiole) = photograph(
                drawing, s, kind,
                angle=s.uniform(-15, 15),
                scale=s.uniform(0.85, 1.1),
                shift=s.uniform(-10, 10, 2),
                light=1.05 if lab else s.uniform(0.8, 1.15),
                tones=(1, 1, 1) if lab else tones[farm])
            name = f"{n:06d}"
            Image.fromarray(photo).save(
                DEST / "photos" / f"{name}.jpg", quality=90)
            for folder, arr in (("masks", mask),
                                ("lesions", ids)):
                Image.fromarray(arr).save(
                    DEST / folder / f"{name}.png")
            place = CITIES[city[farm]]
            photos.append([
                n, leaf_i, f"F{farm + 1:02d}", place,
                truth, lab_label, kind, *np.round(tip, 1),
                *np.round(petiole, 1), int(ids.max())])
            for k in range(1, ids.max() + 1):
                ys, xs = np.nonzero(ids == k)
                if len(xs):
                    boxes.append([n, k, truth, xs.min(),
                                  ys.min(), xs.max() + 1,
                                  ys.max() + 1])
    # 2027: Dr. Edson reviews 300 photos; Bia labels the same
    chosen = sorted(s.choice(n, 300, replace=False) + 1)
    by_photo = {f[0]: f for f in photos}
    for k in chosen:
        truth, rot = by_photo[k][4], by_photo[k][5]
        intens = 0.5 if rot != truth else s.uniform(0.4, 1.4)
        review.append([k, rot,
                       label(s, truth, intens, 1.2),
                       label(s, truth, intens, 0.5)])
    write("photos.csv",
          ["photo", "leaf", "farm", "city",
           "truth", "label", "background", "tip_x",
           "tip_y", "petiole_x", "petiole_y", "lesions"],
          photos)
    write("boxes.csv", ["photo", "lesion", "type", "x0", "y0",
                        "x1", "y1"], boxes)
    write("review.csv",
          ["photo", "edson_2026", "edson_2027", "bia"],
          review)
    return n


def write(name, header, rows):
    path = DEST / name
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


if __name__ == "__main__":
    print(f"{generate()} photos written in {DEST}")
