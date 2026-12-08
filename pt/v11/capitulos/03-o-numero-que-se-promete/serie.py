"""Peças em série e em paralelo: a conta do slide 27 e a das
peças da Garça."""
from math import prod

MES = 30 * 24 * 60                    # minutos em 30 dias


def fora(d):
    """Minutos fora do ar num mês de 30 dias."""
    return (1 - d) * MES


def serie(pecas):         # todas precisam estar no ar
    return prod(pecas)


def paralelo(pecas):      # basta uma estar no ar
    return 1 - prod(1 - d for d in pecas)


print("duas peças de 99%:")
print(f"  em série:    {serie([0.99, 0.99]):.4%}")
print(f"  em paralelo: {paralelo([0.99, 0.99]):.4%}")

camadas = [0.9999] * 5
print("\no slide 27: cinco camadas de 99,99%, em fila")
d = paralelo(camadas)
print(f"  a fórmula do slide (paralelo): {d:.6%}")
d = serie(camadas)
print(f"  a conta certa (série): {d:.3%},"
      f" {fora(d):.1f} min/mês")

garca = {"provedor do WhatsApp": 0.999,
         "internet do Ninho": 0.995,
         "energia (nobreak)": 0.998,
         "servidor": 0.999,
         "banco": 0.9995,
         "servidor de modelo": 0.997}
print("\nas peças da Garça, em série:")
for peca, d in garca.items():
    print(f"  {peca:22s} {d:.2%}  {fora(d):4.0f} min/mês")
d = serie(garca.values())
print(f"  {'o assistente':22s} {d:.2%}  {fora(d):4.0f}"
      " min/mês")
