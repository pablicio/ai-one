"""Quanto custaria rodar o gabarito num modelo pago: a amostra
rápida do capítulo 25 (85 perguntas) e o gabarito completo
(300), uma vez e todas as noites de um mês. Os tokens por
pergunta são os do caminho fixo medidos no capítulo 13; os
preços, os da tabela da Anthropic de 6/10/2026."""
import json

PRECOS = {"Haiku 5.5": (0.10, 0.50),     # US$ por milhão
          "Sonnet 5.5": (2.0, 10.0),     # (lidos, escritos)
          "Opus 5.5": (4.0, 20.0)}
DOLAR = 5.40

with open("tokens.json", encoding="utf-8") as f:
    fixo = json.load(f)["fixo"]
lidos = sum(x["lidos"] for x in fixo) / len(fixo)
escritos = sum(x["escritos"] for x in fixo) / len(fixo)
print(f"por pergunta: {lidos:.0f} tokens lidos, "
      f"{escritos:.0f} escritos")
print("reais        85 perguntas  300 perguntas  30 noites")
for nome, (ler, escrever) in PRECOS.items():
    uma = (lidos * ler + escritos * escrever) / 1e6 * DOLAR
    print(f"{nome:11s} {85 * uma:13.2f} {300 * uma:14.2f}"
          f" {30 * 300 * uma:10.2f}")
