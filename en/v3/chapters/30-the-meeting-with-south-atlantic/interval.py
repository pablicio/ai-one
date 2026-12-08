import numpy as np

from policies import policies

test, values, rules = policies()
jussara, _, model, _ = rules.values()
rng = np.random.default_rng(0)
diffs = []
for _ in range(1_000):
    i = rng.integers(0, len(values), len(values))
    diffs.append(values[i][model[i]].sum()
                 - values[i][jussara[i]].sum())
low, mid, high = np.percentile(diffs, [2.5, 50, 97.5])
print(f"extra profit of the model: {mid:,.0f}"
      f" (95% between {low:,.0f} and {high:,.0f})")
print(f"resamples in which the model loses: "
      f"{np.mean(np.array(diffs) < 0):.1%}")
