"""A U-Net da difusão: prevê o ruído de um sprite sabendo em
que passo do processo ele está."""
import math

import torch
from torch import nn


def relogio(t, d=128):
    """O passo t como d números: pares de seno e cosseno, cada
    par um ponteiro girando numa velocidade."""
    metade = d // 2
    k = torch.arange(metade)
    velocidade = torch.exp(-math.log(10000) * k / metade)
    angulo = t.float()[:, None] * velocidade[None]
    return torch.cat([angulo.sin(), angulo.cos()], dim=1)


class Bloco(nn.Module):
    """Bloco residual que recebe também o relógio."""

    def __init__(self, entra, sai, d_tempo=128):
        super().__init__()
        self.n1 = nn.GroupNorm(8, entra)
        self.c1 = nn.Conv2d(entra, sai, 3, padding=1)
        self.tempo = nn.Linear(d_tempo, sai)
        self.n2 = nn.GroupNorm(8, sai)
        self.c2 = nn.Conv2d(sai, sai, 3, padding=1)
        self.atalho = nn.Identity()
        if entra != sai:
            self.atalho = nn.Conv2d(entra, sai, 1)
        self.ativa = nn.SiLU()

    def forward(self, x, tempo):
        h = self.c1(self.ativa(self.n1(x)))
        h = h + self.tempo(tempo)[:, :, None, None]
        h = self.c2(self.ativa(self.n2(h)))
        return self.atalho(x) + h


class UNet(nn.Module):
    def __init__(self, c=(32, 64, 128)):
        super().__init__()
        self.mlp_tempo = nn.Sequential(nn.Linear(128, 128),
                                       nn.SiLU(),
                                       nn.Linear(128, 128))
        self.entrada = nn.Conv2d(4, c[0], 3, padding=1)
        self.desce1 = Bloco(c[0], c[0])        # 32 x 32
        self.reduz1 = nn.Conv2d(c[0], c[1], 4, 2, 1)
        self.desce2 = Bloco(c[1], c[1])        # 16 x 16
        self.reduz2 = nn.Conv2d(c[1], c[2], 4, 2, 1)
        self.meio = Bloco(c[2], c[2])          # 8 x 8
        self.amplia2 = nn.ConvTranspose2d(c[2], c[1], 4, 2, 1)
        self.sobe2 = Bloco(2 * c[1], c[1])     # 16 x 16
        self.amplia1 = nn.ConvTranspose2d(c[1], c[0], 4, 2, 1)
        self.sobe1 = Bloco(2 * c[0], c[0])     # 32 x 32
        self.saida = nn.Sequential(
            nn.GroupNorm(8, c[0]), nn.SiLU(),
            nn.Conv2d(c[0], 4, 3, padding=1))

    def forward(self, x, t):
        tempo = self.mlp_tempo(relogio(t))
        a = self.desce1(self.entrada(x), tempo)
        b = self.desce2(self.reduz1(a), tempo)
        m = self.meio(self.reduz2(b), tempo)
        ponte2 = torch.cat([self.amplia2(m), b], dim=1)
        b2 = self.sobe2(ponte2, tempo)
        ponte1 = torch.cat([self.amplia1(b2), a], dim=1)
        a2 = self.sobe1(ponte1, tempo)
        return self.saida(a2)
