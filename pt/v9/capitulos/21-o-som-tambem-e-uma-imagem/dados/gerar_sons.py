"""Os efeitos sonoros do Teo, sintetizados: moeda, pulo, golpe
e passo, cada um com variações de altura, duração e brilho."""
import numpy as np

TAXA = 16000                     # amostras por segundo
N = 8192                         # 0,512 segundo
TIPOS = ["moeda", "pulo", "golpe", "passo"]
t = np.arange(N) / TAXA


def envelope(ataque, queda):
    """Sobe em `ataque` segundos; cai à metade a cada
    `queda` segundos."""
    sobe = np.clip(t / ataque, 0, 1)
    return sobe * 0.5 ** (np.maximum(t - ataque, 0) / queda)


def moeda(rng):
    f1 = rng.uniform(900, 1300)
    troca = rng.uniform(0.05, 0.08)
    f = np.where(t < troca, f1, f1 * 4 / 3)   # sobe uma quarta
    fase = 2 * np.pi * np.cumsum(f) / TAXA
    som = np.sin(fase) + 0.3 * np.sin(2 * fase)
    return som * envelope(0.003, rng.uniform(0.06, 0.12))


def pulo(rng):
    f0, f1 = rng.uniform(180, 260), rng.uniform(600, 900)
    duracao = rng.uniform(0.15, 0.25)
    f = f0 + (f1 - f0) * np.clip(t / duracao, 0, 1)
    fase = 2 * np.pi * np.cumsum(f) / TAXA
    som = np.sign(np.sin(fase)) * 0.5               # quadrada
    return som * envelope(0.005, duracao / 2)


def golpe(rng):
    ruido = rng.normal(0, 1, N)
    suave = np.convolve(ruido, np.ones(8) / 8, mode="same")
    baque = np.sin(2 * np.pi * rng.uniform(60, 110) * t)
    queda = envelope(0.002, rng.uniform(0.03, 0.06))
    return (0.6 * suave + baque) * queda


def passo(rng):
    som = np.zeros(N)
    for inicio in (0.0, rng.uniform(0.18, 0.28)):
        k = int(inicio * TAXA)
        estalo = envelope(0.001, 0.01)[:800]
        clique = rng.normal(0, 1, 800) * estalo
        clique = np.convolve(clique, np.ones(20) / 20,
                             mode="same")
        som[k:k + 800] += clique[:N - k] * 3
    return som


def sons(n_por_tipo=200, semente=0):
    """(n, N) ondas entre -1 e 1, e o tipo de cada uma."""
    rng = np.random.default_rng(semente)
    feitos, tipos = [], []
    for k, gera in enumerate([moeda, pulo, golpe, passo]):
        for _ in range(n_por_tipo):
            onda = gera(rng)
            feitos.append(0.9 * onda / np.abs(onda).max())
            tipos.append(k)
    return np.stack(feitos).astype(np.float32), np.array(tipos)
