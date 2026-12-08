from information import cross_entropy
from predictions import CUSTOMERS, counting, groove

occurred = [actual for _, actual in CUSTOMERS]
systems = [("Groove", groove), ("counting", counting)]
for name, system in systems:
    predictions = [system(h) for h, _ in CUSTOMERS]
    hits = sum(1 for q, actual in zip(predictions, occurred)
                  if q.index(max(q)) == actual)
    h = cross_entropy(predictions, occurred)
    print(f"{name:9} hits {hits} of {len(occurred)}, "
          f"cross-entropy {h:.3f} bits")
