from information import cross_entropy
from predictions import CUSTOMERS

occurred = [actual for _, actual in CUSTOMERS]


def groove_with(c, history):
    guess = history.index(max(history))
    return [c if g == guess else (1 - c) / 3 for g in range(4)]


for i in range(10, 20):
    c = i / 20
    predictions = [groove_with(c, h) for h, _ in CUSTOMERS]
    h = cross_entropy(predictions, occurred)
    print(f"c = {c:.2f}: {h:.3f} bits")
