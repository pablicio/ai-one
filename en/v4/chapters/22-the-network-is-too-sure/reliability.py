from reader.calibrate import calibration_error, by_bin
from reader.load import reader, probabilities
from reader.data import MNIST, CardBoxes

model = reader()
valid = CardBoxes("validation")
sets = [("MNIST, test", MNIST("test")),
        ("cards, validation", valid)]
for name, d in sets:
    p = probabilities(model, d.images)
    confidence, predicted = p.max(dim=1)
    accuracy = (predicted == d.labels).float().mean()
    print(f"{name:19} accuracy {accuracy:.2%}, mean confidence"
          f" {confidence.mean():.2%}, ECE"
          f" {calibration_error(p, d.labels):.2%}")

print(f"\n{'bin':>11} {'boxes':>7}"
      f" {'confidence':>10} {'accuracy':>8}")
for a, b, k, conf, correct in by_bin(p, d.labels):
    print(f"{a:5.1f}–{b:3.1f} {k:7} {conf:10.1%} {correct:8.1%}")
