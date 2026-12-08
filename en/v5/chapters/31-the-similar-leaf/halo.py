"""Photos of halo blight, the disease outside the set."""
from pathlib import Path

import numpy as np
from PIL import Image

from data.camera import photograph
from data.drawing import draw

DEST = Path("data/halo-blight")
DEST.mkdir(parents=True, exist_ok=True)
s = np.random.default_rng(31)
for n in range(1, 61):
    intensity = s.uniform(0.6, 1.4)
    drawing = draw(31_000 + n, "halo-blight", intensity)
    background = str(s.choice(["soil", "litter"]))
    photo, _, _, _ = photograph(drawing, s, background,
                                angle=s.uniform(-15, 15),
                                scale=s.uniform(0.85, 1.1),
                                shift=s.uniform(-10, 10, 2),
                                light=s.uniform(0.8, 1.15))
    Image.fromarray(photo).save(DEST / f"{n:02d}.jpg",
                                quality=90)
print(f"60 photos in {DEST}")
