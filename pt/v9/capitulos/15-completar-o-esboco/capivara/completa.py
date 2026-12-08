"""Usar a difusão a partir de um desenho que já existe:
refinar um esboço e completar uma região apagada."""
import numpy as np
import torch

from capivara.ddim import passo_ddim
from capivara.difusao import pula
from capivara.sprites import cores_rgba


def esboco(idx, paleta):
    """A silhueta de um sprite: a cor mais comum dele por
    dentro e a cor mais escura da paleta no contorno."""
    pintado = idx > 0
    base = np.bincount(idx[pintado]).argmax()
    escura = cores_rgba(paleta)[1:, :3].sum(1).argmin() + 1
    p = np.pad(pintado, 1)
    miolo = (p[:-2, 1:-1] & p[2:, 1:-1]
             & p[1:-1, :-2] & p[1:-1, 2:])
    saida = np.where(pintado, base, 0)
    saida[pintado & ~miolo] = escura
    return saida


@torch.no_grad()
def refina(rede, x0, t0, alfa_barra, passos=50, eta=1.0):
    """Leva o desenho ao passo t0 e volta dali até o 0."""
    x = pula(x0, t0, alfa_barra)
    agenda = torch.linspace(t0, 0, passos + 1).round().long()
    agenda = agenda.tolist()
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = rede(x, torch.full((len(x),), t))
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, eta)
    return x


@torch.no_grad()
def completa(rede, x0, guarda, alfa_barra, passos=50, eta=1.0):
    """Gera onde `guarda` é 0 e mantém x0 onde é 1."""
    T = len(alfa_barra) - 1
    x = torch.randn_like(x0)
    agenda = torch.linspace(T, 0, passos + 1).round().long()
    agenda = agenda.tolist()
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = rede(x, torch.full((len(x),), t))
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, eta)
        conhecido = pula(x0, t_ant, alfa_barra)
        x = guarda * conhecido + (1 - guarda) * x
    return x
