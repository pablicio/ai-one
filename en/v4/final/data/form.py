"""The answer card: ten questions, three boxes each."""
import numpy as np
from PIL import Image

from data.draw import SIDE, draw
from data.strokes import STROKES

BOX, STEP = 40, 48       # side of the box and spacing
MARGIN_X, MARGIN_Y = 20, 60
WIDTH = MARGIN_X * 2 + 2 * STEP + BOX
HEIGHT = MARGIN_Y + 9 * STEP + BOX + 20


def position(question, box):
    """The top-left corner of a box on the card."""
    return MARGIN_X + box * STEP, MARGIN_Y + question * STEP


def style(rng):
    """One person's way of writing."""
    return {"barred_seven": rng.random() < 0.55,
            "serif_one": rng.random() < 0.5,
            "open_four": rng.random() < 0.4,
            "thickness": rng.uniform(9, 16),
            "leading_zeros": rng.random() < 0.5}


def variant(digit, e):
    v = STROKES[digit]
    if digit == 7:
        return v[1] if e["barred_seven"] else v[0]
    if digit == 1:
        return v[1] if e["serif_one"] else v[0]
    if digit == 4:
        return v[1] if e["open_four"] else v[0]
    return v[0]


def answer_boxes(answer, e):
    """The three written digits; None is a blank box."""
    if answer is None:
        return [None, None, None]
    text = f"{answer:03d}"
    if not e["leading_zeros"]:
        text = f"{answer:>3d}"
    return [None if c == " " else int(c) for c in text]


def card(answers, e, rng):
    """The scanned sheet: paper, boxes, ink and noise."""
    sheet = np.full((HEIGHT, WIDTH), 235.0)
    for q, answer in enumerate(answers):
        for k, d in enumerate(answer_boxes(answer, e)):
            x, y = position(q, k)
            sheet[y:y + BOX, [x, x + BOX - 1]] = 150
            sheet[[y, y + BOX - 1], x:x + BOX] = 150
            if d is None:
                continue
            th = e["thickness"] * rng.uniform(0.9, 1.1)
            img = draw(variant(d, e), rng, th)
            side = BOX - 6
            img = img.resize((side, side), Image.LANCZOS)
            ink = np.asarray(img, dtype=float) / 255
            dx, dy = rng.integers(1, 6, size=2)
            region = sheet[y + dy:y + dy + BOX - 6,
                           x + dx:x + dx + BOX - 6]
            np.minimum(region, 235 - 195 * ink, out=region)
    sheet += rng.normal(0, 6, sheet.shape)    # the scanner
    return np.clip(sheet, 0, 255).astype(np.uint8)
