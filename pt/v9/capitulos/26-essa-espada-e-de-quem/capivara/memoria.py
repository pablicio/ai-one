"""Memória: o sprite gerado é um desenho da Nina? O vizinho
mais parecido, medido só nos pixels pintados."""
import numpy as np


def parecido(sprite, nina):
    """Contra cada sprite da Nina: a fração de pixels iguais
    entre os que estão pintados em um dos dois."""
    pintado = (sprite > 0) | (nina > 0)
    iguais = ((sprite == nina) & pintado).sum(axis=(1, 2))
    return iguais / pintado.sum(axis=(1, 2))


def vizinhos(gerados, nina):
    """Para cada gerado, o sprite da Nina mais parecido e o
    quanto ele se parece."""
    quem, quanto = [], []
    for s in gerados:
        p = parecido(s, nina)
        quem.append(p.argmax())
        quanto.append(p.max())
    return np.array(quem), np.array(quanto)


def repeticoes(nina):
    """Quantas vezes cada sprite aparece, idêntico, no
    conjunto."""
    planos = nina.reshape(len(nina), -1)
    _, volta, quantos = np.unique(planos, axis=0,
                                  return_inverse=True,
                                  return_counts=True)
    return quantos[volta.ravel()]
