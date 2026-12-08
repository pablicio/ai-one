"""Os sprites da Nina: carregar, converter e mostrar."""
import csv
from pathlib import Path

import numpy as np
from PIL import Image

BRUTOS = Path(__file__).parent.parent / "dados" / "brutos"
CLASSES = ["espada", "machado", "pocao", "escudo",
           "ferradura", "bolsa"]
CREME = np.array([236, 230, 214]) / 255  # fundo das grades


def carrega():
    """Índices (n, 32, 32), classes (n,) e paleta (20, 3)."""
    d = np.load(BRUTOS / "sprites.npz")
    return d["indices"], d["classes"], d["paleta"]


def itens():
    with open(BRUTOS / "itens.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cores_rgba(paleta):
    """A paleta em RGBA de 0 a 1; a cor 0 vira (0, 0, 0, 0)."""
    alfa = np.full((len(paleta), 1), 255, np.uint8)
    cores = np.concatenate([paleta, alfa], axis=1) / 255
    cores[0] = 0
    return cores.astype(np.float32)


def rgba(indices, paleta):
    """Índices (n, 32, 32) -> RGBA (n, 4, 32, 32), de 0 a 1."""
    return cores_rgba(paleta)[indices].transpose(0, 3, 1, 2)


def grade(img, caminho, colunas=8, zoom=6):
    """Grava sprites RGBA lado a lado num PNG."""
    n, _, alto, largo = img.shape
    linhas = -(-n // colunas)
    forma = (linhas * (alto + 2), colunas * (largo + 2), 3)
    tela = np.ones(forma) * CREME
    for k, s in enumerate(np.clip(img, 0, 1)):
        y = k // colunas * (alto + 2) + 1
        x = k % colunas * (largo + 2) + 1
        alfa = s[3][..., None]
        cor = s[:3].transpose(1, 2, 0)
        janela = (slice(y, y + alto), slice(x, x + largo))
        fundo = tela[janela]
        tela[janela] = alfa * cor + (1 - alfa) * fundo
    im = Image.fromarray((tela * 255).round().astype(np.uint8))
    tamanho = (im.width * zoom, im.height * zoom)
    im.resize(tamanho, Image.NEAREST).save(caminho)
