import sys

import matplotlib.pyplot as plt
import torch

from data.summer import ANSWER_KEY, VALENTINA
from data.summer import summer_card
from reader.audit import record, reread
from reader.load import reader
from reader.decide import REVIEW, TEMPERATURE, threshold
from reader.night import read_card
from reader.crop import box

house = reader("models/reader_house.pt")
lim = threshold(160, 3 * REVIEW)

# Friday: Valentina's score
application, sheet, _, _ = summer_card(VALENTINA)
read = read_card(house, sheet)
score = sum(read_v == key
            for (_, read_v, _), key in zip(read, ANSWER_KEY))
reviewed = sum(p < lim for _, _, p in read)
print(f"application {application}: {score} of 10,"
      f" {reviewed} reviewed by the clerks\n")

# Saturday: the challenge
CHALLENGED, QUESTION = int(sys.argv[1]), int(sys.argv[2])
i = CHALLENGED - 60_000
application, sheet, answers, _ = summer_card(i)
with open("challenge.jsonl", "w", encoding="utf-8") as f:
    r = record(f, application, QUESTION - 1, sheet, house, lim)
print(f"application {application}, question {QUESTION}:")
print(f"  reader {r['model']}, card {r['card']}")
for k, c in enumerate(r["boxes"]):
    if c is None:
        print(f"  box {k + 1}: blank")
        continue
    p = (torch.tensor(c["logits"]) / TEMPERATURE).softmax(0)
    (p1, p2), (d1, d2) = (v.tolist() for v in p.topk(2))
    print(f"  box {k + 1}: read {d1} with {p1:.4f};"
          f" then, {d2} with {p2:.4f}")
print(f"  text [{r['text']}],"
      f" confidence {r['confidence']:.4f},"
      f" threshold {r['threshold']:.3f}: {r['destination']}")
print("  reread:", reread(r, sheet, house))
print(f"  answer key {ANSWER_KEY[QUESTION - 1]}; on the paper,"
      f" {answers[QUESTION - 1]}")

fig, axes = plt.subplots(1, 3, figsize=(4.5, 1.8))
for k, ax in enumerate(axes):
    ax.imshow(box(sheet, QUESTION - 1, k), cmap="gray_r")
    ax.axis("off")
fig.tight_layout()
fig.savefig("contestada.png", dpi=400)
