import numpy as np

from reader.load import reader
from reader.decide import REVIEW, TEMPERATURE, threshold
from reader.answer import read_answer

ANSWER_KEY = [42, 7, 315, 128, 9, 640, 77, 501, 18, 999]
PRINTED = 1_450     # printed characters on a card
THRESHOLD = threshold(160, 3 * REVIEW)   # three boxes per answer

# the whole file in memory, at once
d = dict(np.load("data/raw/winter_cards.npz"))
cards = np.where(d["splits"] == "validation")[0]


def written(answer, zeros):
    """What the three boxes should contain."""
    if answer < 0:
        return "   "
    return f"{answer:03d}" if zeros else f"{answer:>3d}"


def check(model, t):
    """Count the errors of each size on the cards."""
    keys = ["digits", "errors", "answers", "scores",
            "candidates", "review", "escape"]
    c = dict.fromkeys(keys, 0)
    for n in cards:
        sheet, scores = d["sheets"][n], 0
        for q in range(10):
            r = int(d["answers"][n][q])
            truth = None if r < 0 else r
            right = written(r, d["zeros"][n])
            text, read, p = read_answer(model, sheet, q, t)
            c["digits"] += sum(a != " " for a in right)
            pairs = zip(right, text)
            c["errors"] += sum(a != b for a, b in pairs)
            c["answers"] += read != truth
            key = ANSWER_KEY[q]
            scores += (read == key) != (truth == key)
            if read == "invalid" or p < THRESHOLD:
                c["review"] += 1
            else:
                c["escape"] += read != truth
        c["scores"] += scores
        c["candidates"] += scores > 0
    return c


characters = (PRINTED + 30) * len(cards)


def rates(c):
    t = characters
    return {"accuracy per character": 1 - c["errors"] / t,
            "accuracy per digit": 1 - c["errors"] / c["digits"],
            "accuracy per answer": 1 - c["answers"] / 600}


mnist = check(reader("models/reader_mnist.pt"), 1.315)
house = check(reader("models/reader_house.pt"), TEMPERATURE)
tm, tc = rates(mnist), rates(house)
print(f"threshold per answer: {THRESHOLD:.3f}\n")
print(f"{'':24} {'mnist':>7} {'house':>7}")
for name in tm:
    print(f"{name:24} {tm[name]:7.2%} {tc[name]:7.2%}")
for name, key in [("questions, wrong score", "scores"),
                  ("candidates, wrong score", "candidates"),
                  ("answers in review", "review"),
                  ("wrong among those read", "escape")]:
    print(f"{name:24} {mnist[key]:7} {house[key]:7}")
