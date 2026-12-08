"""The summer scanner: each card, when it is asked for."""
import numpy as np

from data.form import card, style

ANSWER_KEY = [17, 714, 1, 280, 71, 365, 8, 117, 47, 900]
CARDS = 24_600
VALENTINA = 1_877                   # her position in the stack


def answers(rng):
    r = []
    for right in ANSWER_KEY:
        u = rng.random()
        if u < 0.06:
            r.append(None)          # left blank
        elif u < 0.50:
            r.append(right)
        else:
            r.append(int(rng.integers(0, 1000)))
    return r


def summer_card(i):
    """Card i of the stack: application, sheet, answers."""
    rng = np.random.default_rng([2027, i])
    e, r = style(rng), answers(rng)
    if i == VALENTINA:              # studied since the winter
        e.update(barred_seven=True, serif_one=True,
                 leading_zeros=True)
        r = ANSWER_KEY[:9] + [90]
    sheet = card(r, e, rng)
    return 60_000 + i, sheet, r, e["leading_zeros"]
