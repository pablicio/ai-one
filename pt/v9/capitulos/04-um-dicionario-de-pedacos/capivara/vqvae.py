"""O VQ-VAE: um dicionário de pedaços e um decodificador
que escolhe uma cor da paleta para cada pixel."""
import torch
import torch.nn.functional as F
from torch import nn


class VQVAE(nn.Module):
    def __init__(self, k=64, d=16, cores=20):
        super().__init__()
        self.cod = nn.Sequential(
            nn.Conv2d(4, 32, 4, 2, 1), nn.ReLU(),  # 16 x 16
            nn.Conv2d(32, 64, 4, 2, 1), nn.ReLU(), # 8 x 8
            nn.Conv2d(64, d, 1))                   # d por casa
        self.dicionario = nn.Embedding(k, d)
        self.dicionario.weight.data.uniform_(-1 / k, 1 / k)
        self.dec = nn.Sequential(
            nn.Conv2d(d, 64, 3, padding=1), nn.ReLU(),
            nn.ConvTranspose2d(64, 32, 4, 2, 1), nn.ReLU(),
            nn.ConvTranspose2d(32, cores, 4, 2, 1))  # notas

    def quantiza(self, z):
        """Troca cada vetor pelo verbete mais próximo."""
        n, d, a, l = z.shape
        v = z.permute(0, 2, 3, 1).reshape(-1, d)
        e = self.dicionario.weight
        dist = (v**2).sum(1, keepdim=True) - 2 * v @ e.T
        dist = dist + (e**2).sum(1)
        codigos = dist.argmin(1)
        q = e[codigos].reshape(n, a, l, d).permute(0, 3, 1, 2)
        return q, codigos.reshape(n, a, l)

    def forward(self, x):
        z = self.cod(x)
        q, codigos = self.quantiza(z)
        atalho = z + (q - z).detach()   # o estimador direto
        return self.dec(atalho), z, q, codigos

    def perda(self, x, indices, beta=0.25):
        notas, z, q, codigos = self(x)
        def soma(t):
            return t.flatten(1).sum(1).mean()
        erro = soma(F.cross_entropy(notas, indices,
                                    reduction="none"))
        livro = soma((q - z.detach()) ** 2)
        compromisso = soma((z - q.detach()) ** 2)
        total = erro + livro + beta * compromisso
        return total, erro, codigos

    @torch.no_grad()
    def reconstroi(self, x):
        """A cor de maior nota, em cada pixel."""
        return self(x)[0].argmax(1)
