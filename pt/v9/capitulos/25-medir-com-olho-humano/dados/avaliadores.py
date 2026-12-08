"""Três avaliadores imitados, para o livro rodar sem pessoas.
Com gente de verdade, os votos vêm da folha preenchida."""
import numpy as np

# nome: (o quanto a cópia pesa, o quanto cada cor pesa, ruído)
GOSTOS = {"Nina": (-2.0, 0.0, 0.3),
          "Gui": (0.0, 0.1, 0.5),
          "Teo": (0.0, 0.0, 1.0)}


def tracos(sprites, nina):
    """O que o olho vê: fundo pintado, número de cores e se o
    sprite é um desenho da Nina."""
    s = sprites
    borda = np.concatenate(
        [s[:, 0], s[:, -1], s[:, :, 0], s[:, :, -1]], axis=1)
    fundo = (borda > 0).mean(axis=1)
    cores = np.array([len(np.unique(s)) for s in sprites])
    dela = []
    for s in sprites:
        pintado = (s > 0) | (nina > 0)
        iguais = ((s == nina) & pintado).sum(axis=(1, 2))
        dela.append((iguais / pintado.sum(axis=(1, 2))).max())
    return fundo, cores, np.array(dela)


def nota(nome, fundo, cores, dela, rng):
    """Uma impressão: o que todos notam, o gosto de cada um e
    o humor do momento."""
    copia, por_cor, ruido = GOSTOS[nome]
    todos = -3 * fundo - 0.3 * np.maximum(cores - 12, 0)
    gosto = copia * (dela >= 0.9) + por_cor * cores
    humor = rng.normal(0, ruido, np.shape(cores))
    return todos + gosto + humor


def vota(nome, pares, vistos, semente=0):
    """0 se escolhe o sprite de cima (A); 1, o de baixo (B)."""
    quem = list(GOSTOS).index(nome)
    rng = np.random.default_rng([semente, quem])
    votos = []
    for (ma, i), (mb, j) in pares:
        a_ = nota(nome, *(t[i] for t in vistos[ma]), rng)
        b_ = nota(nome, *(t[j] for t in vistos[mb]), rng)
        votos.append(int(b_ > a_))
    return np.array(votos)
