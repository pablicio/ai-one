"""Os 2.600 sprites da Nina: 32 x 32, paleta de 20 cores.

Rodar com `python -m dados.gerar_sprites` na pasta do projeto.
"""
import csv
import hashlib
from pathlib import Path

import numpy as np

from dados import itens
from dados.desenho import LADO, PALETA, contorno

SEMENTE = 2019
SAIDA = Path(__file__).parent / "brutos"
CLASSES = ["espada", "machado", "pocao", "escudo",
           "ferradura", "bolsa"]
QUANTOS = [520, 360, 480, 440, 380, 420]
FEMININO = {"espada", "pocao", "ferradura", "bolsa"}


def gerar():
    rng = np.random.default_rng(SEMENTE)
    ordem = np.repeat(np.arange(len(CLASSES)), QUANTOS)
    rng.shuffle(ordem)
    sprites, lista = [], []
    for i, c in enumerate(ordem):
        classe = CLASSES[c]
        rara = rng.random() < 0.25
        img, nome = getattr(itens, classe)(rng, rara)
        sprites.append(contorno(img))
        if rara:
            nome += " rara" if classe in FEMININO else " raro"
        else:
            nome += " comum"
        ano = int(rng.integers(2019, 2026))
        lista.append({"id": i, "classe": classe,
                      "descricao": nome, "ano": ano})
    return np.stack(sprites), lista


def main():
    sprites, lista = gerar()
    SAIDA.mkdir(exist_ok=True)
    classes = [CLASSES.index(i["classe"]) for i in lista]
    paleta = np.array([c[1:] for c in PALETA], np.uint8)
    np.savez_compressed(SAIDA / "sprites.npz",
                        indices=sprites, paleta=paleta,
                        classes=np.array(classes))
    campos = ["id", "classe", "descricao", "ano"]
    with open(SAIDA / "itens.csv", "w", newline="",
              encoding="utf-8") as f:
        w = csv.DictWriter(f, campos)
        w.writeheader()
        w.writerows(lista)
    marca = hashlib.sha256(sprites.tobytes()).hexdigest()[:16]
    print(f"{len(sprites)} sprites de {LADO} x {LADO}, "
          f"{len(PALETA)} cores")
    print("impressão digital:", marca)


if __name__ == "__main__":
    main()
