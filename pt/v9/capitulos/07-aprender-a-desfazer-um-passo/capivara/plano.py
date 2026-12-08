"""Difusão no plano: o rocambole de pontos e uma rede pequena
que prevê o ruído de cada ponto."""
import math

import torch
from torch import nn


def rocambole(n, semente=0):
    """n pontos numa espiral com um pouco de espessura."""
    g = torch.Generator().manual_seed(semente)
    sorteio = torch.rand(n, generator=g)
    giro = 1.5 * math.pi * (1 + 2 * sorteio)  # 1,5 a 4,5 pi
    x, y = giro * torch.cos(giro), giro * torch.sin(giro)
    pontos = torch.stack([x, y], dim=1)
    pontos += 0.4 * torch.randn(n, 2, generator=g)
    return pontos / 7            # quase tudo entre -2 e 2


class RedePlano(nn.Module):
    """Recebe o ponto ruidoso e o passo; devolve o ruído."""

    def __init__(self, largura=128):
        super().__init__()
        self.camadas = nn.Sequential(
            nn.Linear(3, largura), nn.SiLU(),
            nn.Linear(largura, largura), nn.SiLU(),
            nn.Linear(largura, largura), nn.SiLU(),
            nn.Linear(largura, 2))

    def forward(self, x, t):
        tempo = (t.float() / 1000)[:, None]   # de 0 a 1
        return self.camadas(torch.cat([x, tempo], dim=1))
