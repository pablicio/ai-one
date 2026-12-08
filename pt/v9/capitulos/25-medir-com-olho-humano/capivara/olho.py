"""O olho humano como medida: duelos às cegas, a taxa de
vitória com intervalo e a concordância entre avaliadores."""
import itertools

import numpy as np


def monta_duelos(nomes, n, por_duelo, semente=0):
    """Os pares [(modelo, sprite), (modelo, sprite)] de cada
    duelo, com os lados sorteados e a ordem embaralhada."""
    rng = np.random.default_rng(semente)
    pares = []
    for a, b in itertools.combinations(nomes, 2):
        de_a = rng.choice(n, por_duelo, replace=False)
        de_b = rng.choice(n, por_duelo, replace=False)
        for i, j in zip(de_a, de_b):
            lados = [(a, int(i)), (b, int(j))]
            rng.shuffle(lados)          # quem fica em cima
            pares.append(lados)
    rng.shuffle(pares)              # os duelos misturados
    return pares


def wilson(v, n, z=1.96):
    """O intervalo de 95% para uma taxa de v em n."""
    p = v / n
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    meia = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    meia = meia / (1 + z**2 / n)
    return centro - meia, centro + meia


def kappa(a, b):
    """Quanto dois avaliadores concordam além do acaso."""
    a, b = np.asarray(a), np.asarray(b)
    observada = (a == b).mean()
    acaso = sum((a == c).mean() * (b == c).mean()
                for c in np.union1d(a, b))
    return (observada - acaso) / (1 - acaso)
