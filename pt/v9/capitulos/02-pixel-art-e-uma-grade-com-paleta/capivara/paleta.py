"""A paleta como regra: medir e impor."""
import numpy as np

from capivara.sprites import cores_rgba


def distancias(img, paleta):
    """Distância de cada pixel a cada cor: (n, 32, 32, 20)."""
    px = img.transpose(0, 2, 3, 1)[..., None, :]
    dif = px - cores_rgba(paleta)          # (n, 32, 32, 20, 4)
    return np.sqrt((dif ** 2).sum(axis=-1))


def quantiza(img, paleta):
    """O índice da cor mais próxima de cada pixel."""
    return distancias(img, paleta).argmin(axis=-1)


def fora_da_paleta(img, paleta, tolerancia=0.1):
    """Fração dos pixels visíveis longe de todas as cores."""
    d = distancias(img, paleta).min(axis=-1)
    visivel = img[:, 3] > 0.5
    return (d[visivel] > tolerancia).mean()


def distintas(img):
    """Quantas cores RGBA diferentes, em 8 bits por canal."""
    q = (img * 255).round().astype(int).transpose(0, 2, 3, 1)
    return len(np.unique(q.reshape(-1, 4), axis=0))


def meio_transparentes(img):
    """Fração dos pixels nem opacos nem transparentes."""
    a = img[:, 3]
    return ((a > 0.1) & (a < 0.9)).mean()


def soltos(indices):
    """Fração dos pixels pintados sem vizinho pintado."""
    cheio = indices > 0
    p = np.pad(cheio, ((0, 0), (1, 1), (1, 1)))
    viz = (p[:, :-2, 1:-1] | p[:, 2:, 1:-1]
           | p[:, 1:-1, :-2] | p[:, 1:-1, 2:])
    return (cheio & ~viz).sum() / cheio.sum()
