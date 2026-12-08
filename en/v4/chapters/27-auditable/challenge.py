import json

import numpy as np

from reader.audit import reread
from reader.load import reader

ANSWER_KEY = [42, 7, 315, 128, 9, 640, 77, 501, 18, 999]
APPLICATION = 31_877

with open("log.jsonl", encoding="utf-8") as f:
    read = [json.loads(line) for line in f]
with open("review.jsonl", encoding="utf-8") as f:
    reviewed = {(r["application"], r["question"]): r
                for r in map(json.loads, f)}

print(f"{'question':8} {'read':>5}  {'who read':18}"
      f" {'final':>5} {'key':>9}")
score = 0
for r in read:
    if r["application"] != APPLICATION:
        continue
    q, read_v = r["question"], r["read"]
    who, final = "the reader", read_v
    if (APPLICATION, q) in reviewed:
        rev = reviewed[(APPLICATION, q)]
        a, b = rev["clerks"]
        who = f"clerks {a} and {b}"
        final = rev["value"]
    right = final == ANSWER_KEY[q - 1]
    score += right
    print(f"{q:8} {read_v!s:>5}  {who:18} {final!s:>5}"
          f" {ANSWER_KEY[q - 1]:9}{'  right' if right else ''}")
print(f"score: {score} of 10\n")

# months later: the same card, the stored reader
d = dict(np.load("data/raw/winter_cards.npz"))
sheet = d["sheets"][d["applications"] == APPLICATION][0]
r = next(r for r in read
         if (r["application"], r["question"]) == (APPLICATION, 9))
print("in-house reader:", reread(r, sheet, reader(
    "models/reader_house.pt")))
print("MNIST reader:", reread(r, sheet, reader(
    "models/reader_mnist.pt")))
other = sheet.copy()
other[300, 100] += 1                # one pixel, one unit
print("card scanned again:", reread(r, other, reader(
    "models/reader_house.pt")))
