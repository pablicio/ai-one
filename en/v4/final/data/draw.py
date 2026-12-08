"""Draw a digit of strokes with one person's hand."""
import numpy as np
from PIL import Image, ImageDraw

SIDE = 112                       # draw large, reduce afterward


def draw(strokes, rng, thickness):
    """The strokes, deformed at random, from 0 to 255."""
    turn = np.radians(rng.normal(0, 10))
    shear = rng.normal(0, 0.25)
    scale = rng.uniform(0.7, 1.15, size=2)
    M = np.array([[np.cos(turn), -np.sin(turn)],
                  [np.sin(turn), np.cos(turn)]])
    M = M @ np.array([[1, shear], [0, 1]]) * scale
    img = Image.new("L", (SIDE, SIDE), 0)
    pencil = ImageDraw.Draw(img)
    for t in strokes:
        p = np.array(t) - 0.5
        p = p + rng.normal(0, 0.018, p.shape)   # tremor
        p = (p @ M.T + 0.5) * SIDE * 0.7 + SIDE * 0.15
        pencil.line([tuple(q) for q in p], fill=255,
                    width=int(thickness), joint="curve")
    return img
