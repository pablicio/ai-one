"""From the scanned card to the 28-by-28 box the network reads."""
import numpy as np
from PIL import Image

# the card template, printed by the committee: in pixels
BOX, STEP, MARGIN_X, MARGIN_Y = 40, 48, 20, 60
BORDER = 3                    # what is cut from the box
INK_MIN = 20                  # fewer pixels than this: blank


def box(sheet, question, k):
    """The inside of a box: light ink on a zero background."""
    x = MARGIN_X + k * STEP + BORDER
    y = MARGIN_Y + question * STEP + BORDER
    side = BOX - 2 * BORDER
    core = sheet[y:y + side, x:x + side].astype(float)
    ink = 235 - core          # paper 0, ink high
    return np.clip(ink - 30, 0, None)   # drop the noise


def blank(ink):
    return (ink > 60).sum() < INK_MIN


def like_mnist(ink):
    """Fit in 20 by 20 and center by the center of mass."""
    rows = np.where(ink.max(axis=1) > 60)[0]
    cols = np.where(ink.max(axis=0) > 60)[0]
    crop = ink[rows[0]:rows[-1] + 1,
               cols[0]:cols[-1] + 1]
    h, w = crop.shape
    factor = 20 / max(h, w)
    size = (max(1, round(w * factor)), max(1, round(h * factor)))
    img = Image.fromarray((crop / crop.max() * 255)
                          .astype(np.uint8))
    smaller = np.asarray(img.resize(size, Image.LANCZOS), float)
    out = np.zeros((28, 28))
    h, w = smaller.shape
    y0, x0 = (28 - h) // 2, (28 - w) // 2
    out[y0:y0 + h, x0:x0 + w] = smaller
    ys, xs = np.indices(out.shape)
    mass = out.sum()
    dy = round(14 - (ys * out).sum() / mass)
    dx = round(14 - (xs * out).sum() / mass)
    out = np.roll(out, (dy, dx), axis=(0, 1))
    return (out / 255).astype(np.float32)
