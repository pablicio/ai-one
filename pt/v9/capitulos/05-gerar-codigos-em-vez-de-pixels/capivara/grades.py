"""Pontes com o VQ-VAE: sprites viram grades de verbetes, e
grades de verbetes viram sprites."""
import torch


@torch.no_grad()
def codifica(vq, x):
    """A grade de verbetes de cada sprite, (n, 8, 8)."""
    partes = [vq.quantiza(vq.cod(x[i:i + 256]))[1]
              for i in range(0, len(x), 256)]
    return torch.cat(partes)


@torch.no_grad()
def desenha(vq, codigos):
    """Grades de verbetes -> índices da paleta."""
    q = vq.dicionario(codigos).permute(0, 3, 1, 2)
    return vq.dec(q).argmax(1)
