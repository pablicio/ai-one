import torch

from capivara.difusao import agenda_linear
from capivara.volta import amostra

alfa_barra = agenda_linear()
dado = 0.6                         # o único dado que existe


def oraculo(x, passos):
    """Sabe o dado, então sabe exatamente o ruído somado."""
    a = alfa_barra[passos[0]]
    return (x - a ** 0.5 * dado) / (1 - a) ** 0.5


torch.manual_seed(0)
fim, _ = amostra(oraculo, (5000,), alfa_barra)
print(f"5000 voltas: média {fim.mean():.4f}, "
      f"desvio {fim.std():.4f}")
