"""Medir geradores: o classificador do estúdio e Fréchet."""
import numpy as np
import torch
from scipy import linalg
from torch import nn


class Classificador(nn.Module):
    """Uma CNN pequena que diz a classe do item. A penúltima
    camada, 64 números, é a descrição que Fréchet compara."""

    def __init__(self, classes=6):
        super().__init__()
        self.corpo = nn.Sequential(
            nn.Conv2d(4, 16, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2),                            # 16
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2),                            # 8
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(),
            nn.AdaptiveAvgPool2d(1), nn.Flatten())      # 64
        self.saida = nn.Linear(64, classes)

    def forward(self, x):
        return self.saida(self.corpo(x))

    @torch.no_grad()
    def caracteristicas(self, x):
        self.eval()
        partes = [self.corpo(x[i:i + 256])
                  for i in range(0, len(x), 256)]
        return torch.cat(partes).numpy()


def treina_classificador(x, y, epocas=4):
    torch.manual_seed(0)
    rede = Classificador()
    opt = torch.optim.Adam(rede.parameters(), lr=3e-3)
    for _ in range(epocas):
        ordem = torch.randperm(len(x))
        for i in range(0, len(x), 64):
            j = ordem[i:i + 64]
            erro = nn.functional.cross_entropy
            perda = erro(rede(x[j]), y[j])
            opt.zero_grad()
            perda.backward()
            opt.step()
    return rede


def frechet(a, b, eps=1e-6):
    """Fréchet entre as gaussianas ajustadas a a e a b."""
    ma, mb = a.mean(axis=0), b.mean(axis=0)
    ca = np.cov(a, rowvar=False) + eps * np.eye(a.shape[1])
    cb = np.cov(b, rowvar=False) + eps * np.eye(b.shape[1])
    raiz = linalg.sqrtm(ca @ cb).real
    medias = ((ma - mb) ** 2).sum()
    return float(medias + np.trace(ca + cb - 2 * raiz))
