"""Quanto custou o assistente em março: o servidor do clube,
que custa o mesmo com uma mensagem ou com mil, e três modelos
de uma API comercial, que cobram por token. Os tokens de cada
rota vêm de tokens.json; o volume, do apêndice A4."""
import json
from collections import Counter

from assistente.cache import normaliza, pessoal
from dados.trafego import temporada

# o servidor do clube: a nota fiscal e o medidor do nobreak
MAQUINA, MESES = 9600.0, 36      # reais; amortizada em 3 anos
WATTS, TARIFA = 180, 0.92        # média do mês; R$ por kWh
# preços por milhão de tokens, em dólares (lidos, escritos),
# na tabela de 6/10/2026; e o dólar do dia
PRECOS = {"Haiku 5.5": (0.10, 0.50),
          "Sonnet 5.5": (2.0, 10.0),
          "Opus 5.5": (4.0, 20.0)}
DOLAR = 5.40

with open("tokens.json", encoding="utf-8") as f:
    medidos = json.load(f)
media = {rota: {k: sum(x[k] for x in lista) / len(lista)
                for k in ("lidos", "escritos")}
         for rota, lista in medidos.items()}

marco, guardadas = Counter(), {}
for m in temporada():
    if m["quando"].month != 3:
        continue
    chave, t = normaliza(m["texto"]), m["quando"].timestamp()
    idade = t - guardadas.get(chave, -1e9)
    cabe = m["rota"] == "fixo" and not pessoal(m["texto"])
    if cabe and 0 <= idade < 6 * 3600:
        marco["cache"] += 1
        continue
    guardadas[chave] = t
    marco[m["rota"]] += 1
modelo = sum(marco[r] for r in media)
lidos = sum(marco[r] * media[r]["lidos"] for r in media)
escritos = sum(marco[r] * media[r]["escritos"] for r in media)
print(f"março: {sum(marco.values())} mensagens; do cache "
      f"{marco['cache']}; ao modelo {modelo}")
print(f"tokens no mês: {lidos / 1e6:.1f} milhões lidos, "
      f"{escritos / 1e6:.2f} milhões escritos")

fixo = MAQUINA / MESES + WATTS * 24 * 30 / 1000 * TARIFA
print("\nopção          no mês (R$)  por mensagem  empata em")
print(f"servidor     {fixo:12.2f} {fixo / modelo:13.4f}")
for nome, (ler, escrever) in PRECOS.items():
    dolares = (lidos * ler + escritos * escrever) / 1e6
    reais = dolares * DOLAR
    por_msg = reais / modelo
    print(f"{nome:12s} {reais:12.2f} {por_msg:13.4f} "
          f"{fixo / por_msg:10.0f}")
