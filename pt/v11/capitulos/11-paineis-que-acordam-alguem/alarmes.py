"""A segunda semana de março, de 8 a 14, com a queda da quinta
às 15h (capítulo 6), passada por quatro regras de alarme. Cada
mensagem leva um tempo sorteado entre os medidos no capítulo 3
para a rota dela; as repetidas saem do cache; as que chegam
com o servidor fora ficam sem rascunho."""
import datetime as dt
import json
import random
from collections import defaultdict

import matplotlib.dates as datas
import matplotlib.pyplot as plt

from assistente.cache import normaliza, pessoal
from dados.trafego import temporada

with open("tempos.json", encoding="utf-8") as f:
    por_rota = defaultdict(list)
    for t in json.load(f):
        por_rota[t["rota"]].append(t["total"])
QUEDA = (dt.datetime(2026, 3, 11, 15, 0),
         dt.datetime(2026, 3, 11, 15, 12))
ORCAMENTO = 0.01          # o objetivo de 99% (capítulo 3)

rng, guardadas, mensagens = random.Random(11), {}, []
for m in temporada():
    if not dt.date(2026, 3, 8) <= m["quando"].date() <= \
            dt.date(2026, 3, 14):
        continue
    chave, t = normaliza(m["texto"]), m["quando"].timestamp()
    if QUEDA[0] <= m["quando"] < QUEDA[1]:
        segundos = None                       # sem rascunho
    elif (m["rota"] == "fixo" and not pessoal(m["texto"])
          and 0 <= t - guardadas.get(chave, -1e9) < 6 * 3600):
        segundos = 0.1                        # do cache
    else:
        segundos = rng.choice(por_rota[m["rota"]])
        guardadas[chave] = t
    mensagens.append((m["quando"], segundos))

janelas = defaultdict(list)                   # de 5 minutos
for quando, s in mensagens:
    janelas[quando.replace(minute=quando.minute // 5 * 5,
                           second=0)].append(s)
inicio = min(janelas)
todas = [inicio + dt.timedelta(minutes=5 * i)
         for i in range(7 * 24 * 12)]


def queima(fim, minutos):
    """A queima do orçamento nos últimos `minutos`: a fração
    de mensagens sem rascunho dividida pelo orçamento."""
    conta = [s for j in todas
             if fim - dt.timedelta(minutes=minutos) < j <= fim
             for s in janelas[j]]
    falhas = sum(s is None for s in conta)
    return falhas / len(conta) / ORCAMENTO if conta else 0.0


def p90(lista):
    ok = sorted(s for s in lista if s is not None)
    return ok[int(0.9 * (len(ok) - 1))] if len(ok) >= 5 else 0


regras = {
    "alguma acima de 15 s": lambda j: any(
        s is not None and s > 15 for s in janelas[j]),
    "p90 acima de 30 s": lambda j: p90(janelas[j]) > 30,
    "queima rápida (1 h e 5 min, 14,4)": lambda j: (
        queima(j, 60) >= 14.4 and queima(j, 5) >= 14.4),
    "queima lenta (6 h e 30 min, 6)": lambda j: (
        queima(j, 360) >= 6 and queima(j, 30) >= 6),
}
print(f"mensagens na semana: {len(mensagens)}; sem rascunho: "
      f"{sum(s is None for _, s in mensagens)}")
print("regra                               toques")
for nome, dispara in regras.items():
    toques, antes = 0, False
    for j in todas:
        agora = dispara(j)
        toques += agora and not antes   # um por episódio
        antes = agora
    print(f"{nome:35s} {toques:6d}")

horas = sorted({j.replace(minute=0) for j in todas})
por_hora = defaultdict(list)
for quando, s in mensagens:
    por_hora[quando.replace(minute=0, second=0)].append(s)
sinais = [("tráfego (mensagens/h)", lambda l: len(l)),
          ("latência: p90 (s)", p90),
          ("erros: sem rascunho", lambda l: sum(s is None
                                                for s in l)),
          ("saturação: vagas ocupadas",
           lambda l: sum(s or 0 for s in l) / 3600)]
fig, eixos = plt.subplots(4, 1, figsize=(6.4, 6.4),
                         sharex=True)
for ax, (nome, conta) in zip(eixos, sinais):
    ax.plot(horas, [conta(por_hora[h]) for h in horas],
            color="#7A1F2B", linewidth=0.9)
    ax.set_title(nome, fontsize=9, loc="left")
dia = datas.DateFormatter("%d/%m")
eixos[-1].xaxis.set_major_formatter(dia)
fig.tight_layout()
fig.savefig("painel.png", dpi=300)
