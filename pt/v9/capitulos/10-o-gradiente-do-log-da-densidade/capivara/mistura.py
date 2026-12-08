"""Uma densidade conhecida em uma dimensão: duas gaussianas,
em -2 e em 2, com desvio 0,5 — e a mesma densidade borrada por
um ruído gaussiano de desvio `ruido`."""
import math

import torch

CENTROS, DESVIO = (-2.0, 2.0), 0.5


def log_densidade(x, pesos=(0.5, 0.5), ruido=0.0):
    d = (DESVIO ** 2 + ruido ** 2) ** 0.5    # o borrão alarga
    partes = [math.log(w) - (x - c) ** 2 / (2 * d ** 2)
              for w, c in zip(pesos, CENTROS)]
    juntas = torch.logsumexp(torch.stack(partes), dim=0)
    return juntas - math.log(d * math.sqrt(2 * math.pi))


def score(x, pesos=(0.5, 0.5), ruido=0.0):
    """A inclinação do log da densidade, pelo autograd."""
    x = x.detach().requires_grad_(True)
    log_densidade(x, pesos, ruido).sum().backward()
    return x.grad
