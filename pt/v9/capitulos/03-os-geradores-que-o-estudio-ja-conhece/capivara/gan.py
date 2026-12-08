"""A DCGAN do volume 7, para sprites RGBA de 32 x 32."""
import torch
from torch import nn


def sobe(entra, sai):
    """Dobra a altura e a largura: convolução transposta."""
    return [nn.ConvTranspose2d(entra, sai, 4, 2, 1),
            nn.BatchNorm2d(sai), nn.ReLU()]


def desce(entra, sai):
    """Divide a altura e a largura por dois."""
    return [nn.Conv2d(entra, sai, 4, 2, 1),
            nn.BatchNorm2d(sai), nn.LeakyReLU(0.2)]


class Gerador(nn.Module):
    def __init__(self, z=64):
        super().__init__()
        self.z = z
        self.rede = nn.Sequential(
            nn.Linear(z, 128 * 4 * 4),
            nn.Unflatten(1, (128, 4, 4)),
            nn.BatchNorm2d(128), nn.ReLU(),
            *sobe(128, 64), *sobe(64, 32),          # 8, 16
            nn.ConvTranspose2d(32, 4, 4, 2, 1),     # 32
            nn.Sigmoid())

    def forward(self, z):
        return self.rede(z)

    @torch.no_grad()
    def amostra(self, n):
        self.eval()
        x = self(torch.randn(n, self.z))
        self.train()
        return x


class Discriminador(nn.Module):
    def __init__(self):
        super().__init__()
        self.rede = nn.Sequential(
            nn.Conv2d(4, 32, 4, 2, 1), nn.LeakyReLU(0.2),  # 16
            *desce(32, 64), *desce(64, 128),        # 8, 4
            nn.Flatten(), nn.Linear(128 * 4 * 4, 1))

    def forward(self, x):
        return self.rede(x).squeeze(1)
