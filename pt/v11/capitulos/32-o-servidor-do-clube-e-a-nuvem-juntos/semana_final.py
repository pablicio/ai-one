"""A semana da final (26/4 a 2/5) simulada com o relógio da
temporada: o servidor do clube com 4 vagas e 5,8 rascunhos por
minuto (capítulo 9), e duas nuvens SIMULADAS, com atraso e
preço declarados aqui. Na terça da venda, a principal cai das
10h20 às 10h50. A medida é do portão, não das nuvens."""
import datetime as dt
import heapq
import json

from assistente.cache import normaliza, pessoal
from assistente.portao_modelos import Nuvem, Portao
from dados.trafego import temporada

VAGAS, POR_RASCUNHO = 4, 4 * 60 / 5.8     # segundos por vaga
ATRASO = {"principal": 4.0, "reserva": 6.0}  # declarados
QUEDA = (dt.datetime(2026, 4, 27, 10, 20),
         dt.datetime(2026, 4, 27, 10, 50))
with open("tokens.json", encoding="utf-8") as f:
    medidos = json.load(f)
TOKENS = {r: (sum(x["lidos"] for x in v) / len(v),
              sum(x["escritos"] for x in v) / len(v))
          for r, v in medidos.items()}


def chegadas():
    """As mensagens da semana que chegam ao modelo."""
    guardadas, lista = {}, []
    for m in temporada():
        if m["quando"] < dt.datetime(2026, 4, 26):
            continue
        chave = normaliza(m["texto"])
        t = m["quando"].timestamp()
        idade = t - guardadas.get(chave, -1e9)
        cabe = m["rota"] == "fixo" and not pessoal(m["texto"])
        if cabe and 0 <= idade < 6 * 3600:
            continue
        guardadas[chave] = t
        lista.append(m)
    return lista


def simula(portao):
    vagas = [0.0] * VAGAS        # quando cada vaga libera
    esperas, destinos = [], {}
    for m in chegadas():
        t = m["quando"].timestamp()
        espera = max(0.0, vagas[0] - t)
        if portao:
            principal = portao.nuvens[0]
            caiu = QUEDA[0] <= m["quando"] < QUEDA[1]
            principal.no_ar = not caiu
            destino = portao.decide(m, espera)
        else:
            destino = "clube"
        if destino == "clube":
            inicio = max(t, heapq.heappop(vagas))
            heapq.heappush(vagas, inicio + POR_RASCUNHO)
            esperas.append(inicio - t)
        else:
            portao.cobra(destino, *TOKENS[m["rota"]])
            esperas.append(ATRASO[destino])
        destinos[destino] = destinos.get(destino, 0) + 1
    esperas.sort()
    p = lambda q: esperas[int(q * (len(esperas) - 1))] / 60
    return destinos, p(0.5), p(0.9), esperas[-1] / 60


def nuvens():
    return [Nuvem("principal", 0.10 * 5.40, 0.50 * 5.40),
            Nuvem("reserva", 2.0 * 5.40, 10.0 * 5.40)]


CENARIOS = {
    "só o clube": None,
    "com o portão": Portao(nuvens()),
    "tudo pode sair": Portao(nuvens(), so_regras=False)}
print("cenário         clube  nuvem  reserva  p50   p90"
      "   pior   R$")
for nome, portao in CENARIOS.items():
    d, p50, p90, pior = simula(portao)
    gasto = portao.gasto if portao else 0.0
    clube, nuvem = d.get("clube", 0), d.get("principal", 0)
    print(f"{nome:14s} {clube:6d} {nuvem:6d} "
          f"{d.get('reserva', 0):8d} {p50:4.1f} {p90:5.1f} "
          f"{pior:6.1f} {gasto:5.2f}")
print("(esperas em minutos, até o rascunho começar)")
