"""The winter 2026 cards, reread by the clerks."""
from pathlib import Path

import numpy as np

from data.form import card, style

SEED = 2026
SPLITS = {"train": 180, "validation": 60, "test": 60}
ANSWER_KEY = [42, 7, 315, 128, 9, 640, 77, 501, 18, 999]
VALENTINA = 31_877                  # her winter application


def answers_of(rng):
    """What a candidate wrote: right, wrong or nothing."""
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


def make():
    rng = np.random.default_rng(SEED)
    applications = rng.choice(np.arange(10_000, 50_000),
                              size=sum(SPLITS.values()),
                              replace=False)
    end = SPLITS["train"] + SPLITS["validation"] - 1
    applications[end] = VALENTINA      # the last of validation
    splits = np.repeat(list(SPLITS), list(SPLITS.values()))
    sheets, answers, zeros = [], [], []
    for application in applications:
        e = style(rng)
        r = answers_of(rng)
        if application == VALENTINA:   # barred 7, serifed 1
            e.update(barred_seven=True, serif_one=True)
            r = [42, 7, 315, 128, 17, 640, 77, 501, 18, 711]
        sheets.append(card(r, e, rng))
        answers.append([-1 if v is None else v for v in r])
        zeros.append(e["leading_zeros"])
    dest = Path("data/raw")
    dest.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(dest / "winter_cards.npz",
                        sheets=np.stack(sheets),
                        answers=np.array(answers),
                        zeros=np.array(zeros),
                        applications=applications,
                        splits=splits)
    return len(sheets)


if __name__ == "__main__":
    print(f"{make()} cards written")
