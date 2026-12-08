"""O VAE do volume 7, para sprites RGBA de 32 x 32."""
import torch
from torch import nn


class VAE(nn.Module):
    def __init__(self, z=32):
        super().__init__()
        self.z = z
        self.cod = nn.Sequential(
            nn.Conv2d(4, 32, 4, 2, 1), nn.ReLU(),    # 16 x 16
            nn.Conv2d(32, 64, 4, 2, 1), nn.ReLU(),   # 8 x 8
            nn.Conv2d(64, 128, 4, 2, 1), nn.ReLU(),  # 4 x 4
            nn.Flatten(), nn.Linear(128 * 4 * 4, 2 * z))
        self.dec = nn.Sequential(
            nn.Linear(z, 128 * 4 * 4), nn.ReLU(),
            nn.Unflatten(1, (128, 4, 4)),
            nn.ConvTranspose2d(128, 64, 4, 2, 1), nn.ReLU(),
            nn.ConvTranspose2d(64, 32, 4, 2, 1), nn.ReLU(),
            nn.ConvTranspose2d(32, 4, 4, 2, 1), nn.Sigmoid())

    def forward(self, x):
        media, logvar = self.cod(x).chunk(2, dim=1)
        ruido = torch.randn_like(media)
        z = media + ruido * torch.exp(0.5 * logvar)
        return self.dec(z), media, logvar

    def perda(self, x, beta=1.0):
        rec, media, logvar = self(x)
        erro = ((rec - x) ** 2).sum(dim=(1, 2, 3)).mean()
        kl = media**2 + logvar.exp() - 1 - logvar
        kl = 0.5 * kl.sum(dim=1).mean()
        return erro + beta * kl, erro, kl

    @torch.no_grad()
    def amostra(self, n):
        return self.dec(torch.randn(n, self.z))
