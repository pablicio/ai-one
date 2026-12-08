"""Procedência: de onde veio cada sprite. Os dados vão dentro
do PNG e num registro do estúdio, que sobrevive a quem os tira
do arquivo."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, PngImagePlugin

from capivara.memoria import parecido


def impressao(dados):
    """Os 12 primeiros dígitos do SHA-256 dos bytes."""
    return hashlib.sha256(dados).hexdigest()[:12]


def grava(indices, paleta, caminho, meta=None):
    """PNG indexado na paleta, com a cor 0 transparente."""
    img = Image.fromarray(indices.astype(np.uint8))
    img.putpalette(paleta.astype(np.uint8).ravel().tolist())
    info = PngImagePlugin.PngInfo()
    if meta:
        texto = json.dumps(meta, ensure_ascii=False)
        info.add_text("procedencia", texto)
    img.save(caminho, transparency=0, pnginfo=info)


def le(caminho):
    """Os índices e a procedência (None se não houver)."""
    img = Image.open(caminho)
    meta = img.text.get("procedencia")
    return np.array(img), json.loads(meta) if meta else None


def registra(pasta, indices, paleta, meta):
    """Guarda o sprite e uma linha no registro do estúdio."""
    pasta = Path(pasta)
    pasta.mkdir(exist_ok=True)
    marca = impressao(indices.astype(np.uint8).tobytes())
    grava(indices, paleta, pasta / f"{marca}.png", meta)
    linha = {"impressao": marca, **meta}
    novo = not (pasta / "registro.csv").exists()
    with open(pasta / "registro.csv", "a", newline="",
              encoding="utf-8") as f:
        escreve = csv.DictWriter(f, fieldnames=list(linha))
        if novo:
            escreve.writeheader()
        escreve.writerow(linha)
    return marca


def procura(pasta, indices):
    """A linha do registro de um sprite: pela impressão, se ele
    não mudou; senão, pelo registrado mais parecido."""
    with open(Path(pasta) / "registro.csv",
              encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    marca = impressao(indices.astype(np.uint8).tobytes())
    for linha in linhas:
        if linha["impressao"] == marca:
            return linha, 1.0
    guardados = np.stack([
        le(Path(pasta) / f"{linha['impressao']}.png")[0]
        for linha in linhas])
    p = parecido(indices, guardados)
    return linhas[p.argmax()], p.max()
