import torch

from reader.load import reader
from reader.data import CardBoxes
from reader.decide import REVIEW, decide, threshold

valid = CardBoxes("validation")
with torch.no_grad():
    logits = reader()(valid.images)
cards = list(dict.fromkeys(o[0] for o in valid.origin))
check = torch.tensor([o[0] in cards[30:]
                      for o in valid.origin])
logits = logits[check]

# from the check set to the summer: 738 thousand boxes, not all
# written
written = 738_000 * len(valid) / (60 * 30)
print(f"written boxes in the summer: {written:,.0f}")
print(f"review everything: $ {738_000 * REVIEW:,.0f}\n")

print(f"{'error costs':>11} {'threshold':>9} {'reviews':>8}"
      f" {'review':>10} {'errors':>6} {'total':>10}")
for error_cost in [16, 160, 1600]:
    lim = threshold(error_cost)
    _, confidence, reads = decide(logits, lim)
    review = (~reads).float().mean() * written * REVIEW
    errors = (1 - confidence[reads]).sum() / len(reads) * written
    total = review + errors * error_cost
    reviews = 1 - reads.float().mean()
    print(f"$ {error_cost:8,} {lim:9.4f} {reviews:8.1%} $"
          f" {review:7,.0f} {errors:6,.0f} $ {total:7,.0f}")
