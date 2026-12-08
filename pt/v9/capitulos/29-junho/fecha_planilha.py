import csv

# minutos da Nina por item: olhar e ajustar (caps. 27 e 28),
# esboçar em 2 minutos e ajustar, ou desenhar do zero (cap. 1)
MINUTOS = {"aprovado": 0.3, "ajustado": 5.3, "esboço": 7.3,
           "desenhado": 19.2}
COLUNAS = ["meta", *MINUTOS]


def imprime(nome, numeros):
    print(f"{nome:12s}" + "".join(f"{n:10d}" for n in numeros))


with open("entregas.csv", encoding="utf-8") as f:
    planilha = list(csv.DictReader(f))
cabeca = "".join(f"{c:>10s}" for c in COLUNAS)
print(f"{'categoria':12s}{cabeca}")
soma = [0] * len(COLUNAS)
for linha in planilha:
    numeros = [int(linha[c]) for c in COLUNAS]
    soma = [s + n for s, n in zip(soma, numeros)]
    imprime(linha["categoria"], numeros)
imprime("total", soma)

meta, *feitos = soma
horas = [n * m / 60 for n, m in zip(feitos, MINUTOS.values())]
for coluna, n, h in zip(MINUTOS, feitos, horas):
    print(f"  {coluna:10s} {n / meta:4.0%} dos itens, "
          f"{h:4.0f} h da Nina ({h / sum(horas):.0%})")
print(f"  total: {sum(horas):.0f} h; "
      f"à mão seriam {meta * 19.2 / 60:.0f} h")
