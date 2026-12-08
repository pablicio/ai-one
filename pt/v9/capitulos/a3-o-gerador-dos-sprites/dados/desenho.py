"""As regras de desenho da Nina: paleta, tons, formas."""
import numpy as np

LADO = 32

# (nome, R, G, B); o índice da cor é a posição na lista
PALETA = [
    ("transparente", 0, 0, 0),
    ("contorno", 34, 28, 38),
    ("ferro escuro", 88, 96, 112),
    ("ferro", 140, 150, 166),
    ("ferro claro", 214, 222, 232),
    ("ouro escuro", 150, 96, 30),
    ("ouro", 222, 170, 56),
    ("ouro claro", 255, 234, 140),
    ("madeira escura", 92, 56, 36),
    ("madeira", 146, 96, 56),
    ("madeira clara", 196, 146, 92),
    ("vermelho escuro", 140, 30, 44),
    ("vermelho", 220, 60, 60),
    ("azul escuro", 36, 62, 140),
    ("azul", 70, 140, 220),
    ("verde escuro", 34, 104, 58),
    ("verde", 92, 186, 84),
    ("roxo", 128, 72, 170),
    ("vidro", 190, 230, 240),
    ("branco", 250, 250, 245),
]

# cada material: (escuro, médio, claro)
MATERIAL = {
    "ferro": (2, 3, 4), "ouro": (5, 6, 7),
    "madeira": (8, 9, 10), "fogo": (11, 12, 7),
    "gelo": (13, 14, 18), "veneno": (15, 16, 19),
    "cura": (11, 12, 19), "mana": (13, 14, 19),
}
GEMA = {"fogo": 12, "gelo": 14, "veneno": 16, "nenhum": 17}

# o centro de cada pixel: x para a direita, y para baixo
Y, X = np.mgrid[0:LADO, 0:LADO] + 0.5


def tons(luz, mat, claro=0.35, escuro=-0.35):
    """O tom do material em cada pixel, pela luz."""
    e, m, c = MATERIAL[mat]
    return np.where(luz > claro, c,
                    np.where(luz < escuro, e, m))


def pinta(img, mascara, cores):
    """Pinta a máscara com uma cor ou uma grade de cores."""
    img[mascara] = cores[mascara] if np.ndim(cores) else cores


def eixo(comprimento):
    """Coordenadas ao longo (t) e através (s) de uma diagonal
    que sobe para a direita, a partir da ponta de baixo."""
    d = np.array([1.0, -1.0]) / np.sqrt(2)
    base = np.array([16.0, 16.0]) - d * comprimento / 2
    px, py = X - base[0], Y - base[1]
    t = px * d[0] + py * d[1]
    s = (px + py) / np.sqrt(2)
    return t, s


def erode(m):
    """Pixels da máscara com os quatro vizinhos nela."""
    p = np.pad(m, 1)
    return (m & p[:-2, 1:-1] & p[2:, 1:-1]
            & p[1:-1, :-2] & p[1:-1, 2:])


def contorno(img):
    """Pinta de contorno os vizinhos transparentes do item."""
    cheio = img > 0
    p = np.pad(cheio, 1)
    viz = (p[:-2, 1:-1] | p[2:, 1:-1]
           | p[1:-1, :-2] | p[1:-1, 2:])
    img[viz & ~cheio] = 1
    return img
