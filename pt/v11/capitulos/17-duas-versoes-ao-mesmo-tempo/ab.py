"""O teste A/B do prompt novo: metade dos rascunhos com cada
versão, 150 por dia para cada uma, durante 14 dias. A taxa de
aprovação de verdade é 57% na versão atual e 60% na nova; o
teste não sabe disso."""
import math
import random

A, B, POR_DIA, DIAS = 0.57, 0.60, 150, 14
Z = 1.96                               # 95%


def wilson(acertos, n):
    """O intervalo de Wilson (volume 9) de acertos / n."""
    p = acertos / n
    centro = (p + Z**2 / (2 * n)) / (1 + Z**2 / n)
    meio = Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
    meio /= 1 + Z**2 / n
    return centro - meio, centro + meio


def vence(a, b, n):
    """B vence quando a diferença, em erros padrão, passa de
    1,96: menos de 5% de chance, se as duas fossem iguais."""
    juntas = (a + b) / (2 * n)
    erro = math.sqrt(juntas * (1 - juntas) * 2 / n)
    return (b - a) / n > Z * erro


rng = random.Random(17)
a = b = n = 0
print("dia   atual             nova              vence?")
for dia in range(1, DIAS + 1):
    a += sum(rng.random() < A for _ in range(POR_DIA))
    b += sum(rng.random() < B for _ in range(POR_DIA))
    n += POR_DIA
    ia, ib = wilson(a, n), wilson(b, n)
    print(f"{dia:3d}  {a / n:4.0%} [{ia[0]:.0%}, {ia[1]:.0%}]"
          f"  {b / n:4.0%} [{ib[0]:.0%}, {ib[1]:.0%}]  "
          f"{'sim' if vence(a, b, n) else 'não'}")

# duas versões iguais, 2.000 vezes: quantas vezes alguém
# declara vencedor espiando todo dia, e só no 14º dia?
espiando = no_fim = 0
for _ in range(2000):
    a = b = n = 0
    viu = False
    for dia in range(DIAS):
        a += sum(rng.random() < A for _ in range(POR_DIA))
        b += sum(rng.random() < A for _ in range(POR_DIA))
        n += POR_DIA
        viu = viu or vence(a, b, n) or vence(b, a, n)
    espiando += viu
    no_fim += vence(a, b, n) or vence(b, a, n)
print("\nversões iguais, um vencedor falso:")
print(f"  espiando todo dia: {espiando / 20:.1f}%")
print(f"  só no 14º dia:     {no_fim / 20:.1f}%")
