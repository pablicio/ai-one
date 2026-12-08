"""O compressor da difusão latente: um retrato de 64 x 64 vira
um código de 4 x 16 x 16, e o código volta a ser retrato."""
import torch
import torch.nn.functional as F
from torch import nn


class Compressor(nn.Module):
    def __init__(self, cores=20):
        super().__init__()
        self.cod = nn.Sequential(
            nn.Conv2d(4, 32, 4, 2, 1), nn.ReLU(),     # 32 x 32
            nn.Conv2d(32, 64, 4, 2, 1), nn.ReLU(),    # 16 x 16
            nn.Conv2d(64, 4, 1))                 # o código
        self.dec = nn.Sequential(
            nn.Conv2d(4, 64, 3, padding=1), nn.ReLU(),
            nn.ConvTranspose2d(64, 32, 4, 2, 1), nn.ReLU(),
            nn.ConvTranspose2d(32, cores, 4, 2, 1))   # notas
        self.register_buffer("escala", torch.ones(1))

    def comprime(self, x):
        """RGBA de 0 a 1 -> código, quase todo em -1..1."""
        return self.cod(x) / self.escala

    def descomprime(self, codigo):
        """Código -> índice da cor de cada pixel."""
        return self.dec(codigo * self.escala).argmax(1)

    def perda(self, x, indices):
        notas = self.dec(self.cod(x))
        return F.cross_entropy(notas, indices)
