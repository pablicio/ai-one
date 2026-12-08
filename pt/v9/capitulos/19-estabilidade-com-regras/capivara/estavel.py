"""Três regras que estabilizam o treino adversarial: a
normalização espectral, a penalidade R1 e a média móvel."""
import copy

import torch
import torch.nn.functional as F
from torch import nn
from torch.nn.utils.parametrizations import spectral_norm


def com_espectral(D):
    """Cada camada do perito passa a ter ganho no máximo 1."""
    for nome, filho in D.rede.named_children():
        if isinstance(filho, (nn.Conv2d, nn.Linear)):
            D.rede._modules[nome] = spectral_norm(filho)
    return D


def r1(D, real):
    """O quanto a nota do perito muda em volta dos reais."""
    real = real.detach().requires_grad_(True)
    nota = D(real).sum()
    grad, = torch.autograd.grad(nota, real, create_graph=True)
    return grad.pow(2).flatten(1).sum(1).mean()


class Media:
    """Uma cópia calma do gerador, como no capítulo 8."""

    def __init__(self, G, peso=0.995):
        self.G, self.peso = copy.deepcopy(G), peso

    @torch.no_grad()
    def atualiza(self, G):
        for m, p in zip(self.G.parameters(), G.parameters()):
            m.mul_(self.peso).add_(p, alpha=1 - self.peso)
        for m, b in zip(self.G.buffers(), G.buffers()):
            m.copy_(b)


def perda_d(D, real, falso, gama=0.0):
    um = torch.ones(len(real))
    zero = torch.zeros(len(falso))
    bce = F.binary_cross_entropy_with_logits
    perda = bce(D(real), um) + bce(D(falso), zero)
    if gama > 0:
        perda = perda + gama / 2 * r1(D, real)
    return perda
