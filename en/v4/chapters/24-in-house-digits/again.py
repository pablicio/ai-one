import torch

from reader.calibrate import calibration_error, temperature
from reader.load import reader
from reader.data import CardBoxes
from reader.decide import REVIEW, threshold

valid = CardBoxes("validation")
cards = list(dict.fromkeys(o[0] for o in valid.origin))
fit = torch.tensor([o[0] in cards[:30]
                    for o in valid.origin])
check = ~fit
target = valid.labels[check]
written = 738_000 * len(valid) / (60 * 30)

for name in ["mnist", "house"]:
    model = reader(f"models/reader_{name}.pt")
    with torch.no_grad():
        z = model(valid.images)
    t = temperature(z[fit], valid.labels[fit])
    p = (z[check] / t).softmax(dim=1)
    confidence, read = p.max(dim=1)
    correct = read == target
    reads = confidence >= threshold(160)
    review = (~reads).float().mean() * written * REVIEW
    errors = (1 - confidence[reads]).sum() / len(reads) * written
    print(f"reader_{name}: temperature {t:.3f},"
          f" ECE {calibration_error(p, target):.2%}")
    ones = correct[target == 1].float().mean()
    reviews = 1 - reads.float().mean()
    print(f"  ones read right: {ones:.1%}")
    print(f"  reviews {reviews:.1%}: $ {review:,.0f},"
          f" {errors:.0f} expected errors")
