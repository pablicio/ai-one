"""Retratos de tropeiros, 64 x 64, na paleta dos sprites."""
import numpy as np

LADO = 64
Y, X = np.mgrid[0:LADO, 0:LADO] + 0.5
# tons de pele: (sombra, médio, luz), da rampa da madeira
PELE = [(8, 9, 10), (9, 10, 7), (8, 8, 9)]
# preto, castanho, loiro, ruivo, grisalho
CABELO = [1, 8, 6, 11, 4]
CAMISA = [(11, 12), (13, 14), (15, 16), (17, 17), (3, 19)]


def oval(cx, cy, rx, ry):
    return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1


def retrato(rng):
    img = np.zeros((LADO, LADO), dtype=np.int64)
    # a luz vem do alto, à esquerda
    luz = (X - 24) * -0.04 + (Y - 24) * -0.03
    camisa = CAMISA[rng.integers(len(CAMISA))]
    ombros = oval(32, 70, 26, 18)
    img[ombros] = np.where(luz[ombros] > -0.9,
                           camisa[1], camisa[0])
    pele = PELE[rng.integers(len(PELE))]
    pescoco = (abs(X - 32) < 6) & (Y > 38) & (Y < 50)
    img[pescoco] = pele[0]
    rx, ry = rng.uniform(11, 14), rng.uniform(14, 17)
    rosto = oval(32, 30, rx, ry)
    tom = np.where(luz > 0.25, pele[2],
                   np.where(luz < -0.45, pele[0], pele[1]))
    img[rosto] = tom[rosto]
    cabelo = CABELO[rng.integers(len(CABELO))]
    estilo = rng.integers(3)
    topo = rosto & (Y < 30 - ry * 0.45)
    if estilo == 0:                              # curto
        img[topo] = cabelo
    elif estilo == 1:                            # comprido
        volta = oval(32, 28, rx + 3, ry + 2) & ~rosto
        img[volta & (Y < 46)] = cabelo
        img[topo] = cabelo
    else:                                        # chapéu
        y_aba = 30 - ry * 0.55
        aba = (abs(Y - y_aba) < 2) & (abs(X - 32) < rx + 7)
        copa = oval(32, 30 - ry * 0.75, rx * 0.8, ry * 0.45)
        img[aba | copa] = rng.choice([8, 9, 1])
    olho_y = 29 + rng.uniform(-1, 1)
    for lado in (-1, 1):
        olho = (abs(X - 32 - lado * 5) < 1.5)
        img[olho & (abs(Y - olho_y) < 1.5)] = 1
    largura = rng.uniform(2, 5)
    boca = (abs(X - 32) < largura) & (abs(Y - 38) < 0.8)
    img[boca & rosto] = 11
    if rng.random() < 0.3:                       # barba
        img[rosto & (Y > 38.5)] = cabelo
    pintado = img > 0
    p = np.pad(pintado, 1)
    miolo = (p[:-2, 1:-1] & p[2:, 1:-1]
             & p[1:-1, :-2] & p[1:-1, 2:])
    img[pintado & ~miolo] = 1                    # contorno
    return img, CABELO.index(cabelo)


def retratos(n, semente=0):
    """n retratos (n, 64, 64) e a cor do cabelo de cada um."""
    rng = np.random.default_rng(semente)
    feitos = [retrato(rng) for _ in range(n)]
    return (np.stack([f[0] for f in feitos]),
            np.array([f[1] for f in feitos]))
