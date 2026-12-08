import warnings
from collections import Counter

import torch
from torch import nn

from data.summer import CARDS, ANSWER_KEY, summer_card
from reader.load import reader
from reader.decide import REVIEW, threshold
from reader.night import read_card

torch.set_num_threads(1)
house = reader("models/reader_house.pt")
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    int8 = torch.ao.quantization.quantize_dynamic(
        house, {nn.Linear}, dtype=torch.qint8)
THRESHOLD = threshold(160, 3 * REVIEW)


def written(answer, zeros):
    if answer is None:
        return "   "
    return f"{answer:03d}" if zeros else f"{answer:>3d}"


def errors(target, text):
    return sum(a != b for a, b in zip(target, text))


c, wrong = Counter(), []
for i in range(CARDS):
    application, sheet, answers, zeros = summer_card(i)
    readings = zip(read_card(house, sheet),
                   read_card(int8, sheet), answers, ANSWER_KEY)
    for q, (a, b, right, key) in enumerate(readings):
        (text, read, p), (text8, read8, _) = a, b
        target = written(right, zeros)
        c["digits"] += sum(x != " " for x in target)
        c["float"] += errors(target, text)
        c["int8"] += errors(target, text8)
        c["disagree"] += read != read8
        if read == "invalid" or p < THRESHOLD:
            c["review"] += 1
        elif read != right:
            score = (read == key) != (right == key)
            wrong.append((application, q + 1, right, read, p,
                          score))

n = 10 * CARDS
print(f"cards: {CARDS:,}, answers: {n:,},"
      f" written digits: {c['digits']:,}")
for name in ["float", "int8"]:
    print(f"accuracy per digit, {name}:"
          f" {1 - c[name] / c['digits']:.3%}")
print(f"answers where the two disagree: {c['disagree']}")
rev = c["review"]
print(f"review: {rev:,} answers ({rev / n:.1%}),"
      f" $ {rev * 3 * REVIEW:,.0f}")
print(f"read alone: {n - rev:,},"
      f" wrong: {len(wrong)}")
for application, q, right, read, p, score in wrong:
    changes = ", changes the score" if score else ""
    print(f"  {application} question {q:2}: wrote {right},"
          f" read {read}, {p:.4f}{changes}")
