import numpy as np

from capivara.avalia import frechet

rng = np.random.default_rng(0)
a = rng.normal(2.0, 1.0, size=(200_000, 1))
b = rng.normal(5.0, 3.0, size=(200_000, 1))
conta = (2.0 - 5.0) ** 2 + (1.0 - 3.0) ** 2
print(f"pela fórmula de uma dimensão: {conta:.3f}")
print(f"pela função frechet:          {frechet(a, b):.3f}")
print(f"de a contra a mesma gaussiana: "
      f"{frechet(a, rng.normal(2.0, 1.0, (200_000, 1))):.3f}")
