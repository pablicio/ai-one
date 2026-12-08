from information import cross_entropy
from predictions import CUSTOMERS

occurred = [actual for _, actual in CUSTOMERS]
predictions = [[0.25, 0.25, 0.25, 0.25] for _ in CUSTOMERS]
hits = sum(1 for q, actual in zip(predictions, occurred)
              if q.index(max(q)) == actual)
h = cross_entropy(predictions, occurred)
print(f"hits {hits}, cross-entropy {h:.3f} bits")
