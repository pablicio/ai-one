import numpy as np

from in_production import model, scores, reference
from risk.monitor import psi

ref = scores(model(), reference())
rng = np.random.default_rng(0)
# fake weeks: 225 applications drawn from training itself
values = [psi(ref, rng.choice(ref, 225, replace=False))
          for _ in range(500)]
for q in [50, 90, 99]:
    print(f"percentile {q}: {np.percentile(values, q):.3f}")
