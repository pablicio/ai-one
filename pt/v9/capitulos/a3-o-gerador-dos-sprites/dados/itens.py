"""Os seis itens: cada função devolve a grade e o nome."""
import numpy as np

from dados.desenho import (GEMA, LADO, X, Y, eixo, erode,
                           pinta, tons)

ELEMENTOS = ["fogo", "gelo", "veneno"]


def espada(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    lamina = rng.uniform(13, 19)
    cabo = rng.uniform(4, 6)
    t, s = eixo(cabo + 1.6 + lamina + 1)
    luz = -s
    elem = "nenhum"
    if rara and rng.random() < 0.6:
        elem = rng.choice(ELEMENTOS)
    metal = "ouro" if rara and rng.random() < 0.4 else "ferro"
    guarda = "ouro" if rara or rng.random() < 0.3 else "ferro"
    largura = rng.choice([1.0, 1.3, 1.7])
    fim = cabo + 1.6 + lamina
    afina = np.clip((fim - t) / 3, 0.3, 1)
    lam = (t > cabo + 1.6) & (t < fim)
    lam &= np.abs(s) <= largura * afina
    cor = elem if elem != "nenhum" else metal
    pinta(img, lam, tons(luz / largura, cor))
    abas = rng.uniform(2.5, 4.5)
    gua = (t >= cabo) & (t <= cabo + 1.6)
    gua &= np.abs(s) <= abas
    pinta(img, gua, tons(luz / abas, guarda))
    pega = (t > 0.6) & (t < cabo) & (np.abs(s) <= 0.75)
    pinta(img, pega, tons(luz, "madeira"))
    pinta(img, np.hypot(t - 0.4, s) <= 1.3, tons(luz, guarda))
    if rara:
        joia = np.hypot(t - cabo - 0.8, s) <= 0.9
        pinta(img, joia, GEMA[elem])
    return img, "espada de " + cor


def machado(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    cabo = rng.uniform(18, 22)
    t, s = eixo(cabo)
    lado = rng.choice([-1, 1])
    duplo = rara and rng.random() < 0.5
    metal = "ouro" if rara and rng.random() < 0.5 else "ferro"
    pega = (t > 0) & (t < cabo) & (np.abs(s) <= 0.8)
    pinta(img, pega, tons(-s, "madeira"))
    a, b = rng.uniform(3.8, 5), rng.uniform(5, 7)
    tc = cabo - a - 0.5
    elipse = ((t - tc) / a) ** 2 + (s / b) ** 2 <= 1
    frente = lado * s > 0.4
    atras = duplo & (lado * s < -0.4)
    luz = np.where(np.abs(s) > b - 1.3, 1.0, -s / b)
    pinta(img, elipse & (frente | atras), tons(luz, metal))
    nome = "machado duplo de " if duplo else "machado de "
    return img, nome + metal


def pocao(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    tipo = rng.choice(["cura", "mana", "veneno"])
    r = rng.uniform(6, 8.5)
    cx, cy = 16, rng.uniform(19, 21.5)
    if rara and rng.random() < 0.5:  # frasco quadrado
        corpo = np.abs(X - cx) <= r * 0.85
        corpo &= np.abs(Y - cy) <= r * 0.8
    else:
        corpo = np.hypot(X - cx, Y - cy) <= r
    topo = cy - r
    gl = rng.uniform(1.5, 2.5)
    gargalo = (np.abs(X - cx) <= gl) & (Y > topo - 4)
    gargalo &= Y < topo + 1
    rolha = (np.abs(X - cx) <= gl - 0.5) & (Y > topo - 6)
    rolha &= Y <= topo - 4
    nivel = cy + r - 2 * r * rng.uniform(0.5, 0.9)
    pinta(img, corpo | gargalo, 18)
    liquido = corpo & (Y >= nivel)
    pinta(img, liquido, tons(-(X - cx) / r, tipo, 0.7, -0.3))
    borda = np.hypot(X - cx, Y - cy) >= r - 2.2
    brilho = corpo & borda & ~liquido
    brilho &= (X - cx < -0.3 * r) & (Y - cy < 0)
    pinta(img, brilho, 19)
    pinta(img, rolha, tons(-(X - cx), "madeira"))
    return img, "poção de " + tipo


def escudo(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    redondo = rng.random() < 0.45
    if redondo:
        raio = rng.uniform(9, 12)
        corpo = np.hypot(X - 16, Y - 16) <= raio
    else:
        w, meio = rng.uniform(9, 11), rng.uniform(13, 16)
        desce = np.clip((Y - meio) / (28 - meio), 0, 1)
        larg = np.where(Y < meio, w, w * (1 - desce ** 1.5))
        corpo = (Y > 5) & (Y < 28) & (np.abs(X - 16) <= larg)
    borda = corpo & ~erode(corpo)
    luz = -((X - 16) + (Y - 16)) / 18
    campo = rng.choice(ELEMENTOS) if rara else "madeira"
    metal = "ouro" if rara else "ferro"
    pinta(img, corpo, tons(luz, campo))
    if rng.random() < 0.5:
        faixa = corpo & (np.abs(X - 16) <= 1)
        pinta(img, faixa, tons(luz, metal))
    centro = np.hypot(X - 16, Y - 16) <= 2.2
    pinta(img, centro, tons(luz * 3, metal))
    pinta(img, borda, tons(luz, metal))
    nome = "escudo redondo de " if redondo else "escudo de "
    if campo != "madeira":
        return img, nome + metal
    return img, nome + "madeira"


def ferradura(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    cx, cy = 16, rng.uniform(15, 17)
    fora = rng.uniform(9, 10.5)
    dentro = fora - rng.uniform(3, 3.6)
    d = np.hypot(X - cx, Y - cy)
    anel = (d <= fora) & (d >= dentro)
    aberta = (Y > cy + 1.5) & (np.abs(X - cx) < dentro * 0.75)
    corpo = anel & ~aberta
    metal = "ouro" if rara else "ferro"
    luz = -((X - cx) + (Y - cy)) / fora
    pinta(img, corpo, tons(luz, metal))
    meio = (fora + dentro) / 2
    for ang in (-150, -110, -70, -30):
        for lado in (-1, 1):
            a = np.radians(ang if lado == 1 else -180 - ang)
            px = cx + meio * np.cos(a)
            py = cy + meio * np.sin(a)
            furo = np.abs(X - px) < 0.5
            furo &= np.abs(Y - py) < 0.5
            pinta(img, furo & corpo, 1)
    return img, "ferradura de " + metal


def bolsa(rng, rara):
    img = np.zeros((LADO, LADO), np.uint8)
    a, b = rng.uniform(7, 9), rng.uniform(6, 7.5)
    cx, cy = 16, rng.uniform(20, 22)
    corpo = ((X - cx) / a) ** 2 + ((Y - cy) / b) ** 2 <= 1
    topo = cy - b
    boca = np.abs(X - cx) <= 2 + (topo - Y) * 0.8
    boca &= (Y > topo - 4) & (Y <= topo + 1)
    luz = -((X - cx) / a + (Y - cy) / b) * 0.5
    pinta(img, corpo | boca, tons(luz, "madeira"))
    laco = np.abs(X - cx) <= 2.5
    laco &= np.abs(Y - topo - 0.5) < 0.6
    pinta(img, laco, tons(luz, "ouro"))
    moedas = rara or rng.random() < 0.3
    if moedas:
        for _ in range(int(rng.integers(1, 4))):
            mx = cx + rng.uniform(-6, 6)
            my = cy + b - rng.uniform(0, 2)
            moeda = np.hypot(X - mx, Y - my) <= 1.6
            luz = -(X - mx + Y - my)
            pinta(img, moeda, tons(luz, "ouro"))
    return img, "bolsa de " + ("moedas" if moedas else "couro")
