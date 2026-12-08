import json
from collections import Counter
from pathlib import Path

import numpy as np

from reader.audit import record
from reader.load import reader
from reader.decide import REVIEW, threshold

d = dict(np.load("data/raw/winter_cards.npz"))
cards = np.where(d["splits"] == "validation")[0]
house = reader("models/reader_house.pt")
lim = threshold(160, 3 * REVIEW)

# the night: the reader reads and logs each answer
with open("log.jsonl", "w", encoding="utf-8") as f:
    read = [record(f, d["applications"][n], q,
                   d["sheets"][n], house, lim)
            for n in cards for q in range(10)]
print(Counter(r["destination"] for r in read))
size = Path("log.jsonl").stat().st_size
print(f"log: {size:,} bytes")

# the week: two clerks per doubtful answer
with open("review.jsonl", "w", encoding="utf-8") as f:
    for i, r in enumerate(read):
        if r["destination"] == "review":
            n, q = cards[i // 10], i % 10
            value = int(d["answers"][n][q])
            f.write(json.dumps({
                "application": r["application"],
                "question": r["question"],
                "clerks": [i % 12 + 1, (i + 5) % 12 + 1],
                "value": None if value < 0 else value}) + "\n")

r = next(r for r in read
         if (r["application"], r["question"]) == (31_877, 9))
print(json.dumps({k: v for k, v in r.items() if k != "boxes"},
                 ensure_ascii=False, indent=1))
c = r["boxes"][0]
print(f"box 1: input {c['input']},"
      f" {len(c['logits'])} logits")
