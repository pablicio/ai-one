"""As três propostas na mesma régua: reais por mês contra
mensagens ao modelo por mês, e a pior hora contra o que cada
uma dá conta por hora. Os preços da GPU alugada e do
servidor novo são os das propostas (estimativas, não medidas);
o servidor do clube e a API vêm do capítulo 13."""
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

from assistente.cache import normaliza, pessoal
from dados.trafego import temporada

DIAS = 30
# (fixo no mês em R$, R$ por mensagem, rascunhos por hora);
# a GPU: dez vezes o processador, pela proposta (estimativa)
OPCOES = {
    "servidor do clube": (385.90, 0.0, 5.8 * 60),
    "servidor novo com GPU": (32000 / 36 + 450 * 24 * DIAS
                              / 1000 * 0.92, 0.0, 3480),
    "GPU alugada, 24 h": (4.50 * 24 * DIAS, 0.0, 3480),
    "API, Haiku 5.5": (0.0, 9.45 / 14909, None),
    "API, Sonnet 5.5": (0.0, 188.97 / 14909, None),
}


def ao_modelo():
    """As mensagens que chegam ao modelo, mês a mês, depois do
    cache de seis horas (a mesma conta do capítulo 13)."""
    meses, horas, guardadas = Counter(), Counter(), {}
    for m in temporada():
        chave = normaliza(m["texto"])
        t = m["quando"].timestamp()
        idade = t - guardadas.get(chave, -1e9)
        cabe = m["rota"] == "fixo" and not pessoal(m["texto"])
        if cabe and 0 <= idade < 6 * 3600:
            continue
        guardadas[chave] = t
        meses[m["quando"].month] += 1
        horas[m["quando"].replace(minute=0, second=0)] += 1
    return meses, horas


meses, horas = ao_modelo()
MARCO, ABRIL = meses[3], meses[4]
pico = {mes: max(n for h, n in horas.items()
                 if h.month == mes) for mes in (3, 4)}


def custo(opcao, n):
    fixo, por_msg, _ = OPCOES[opcao]
    return fixo + por_msg * n


print(f"ao modelo: março {MARCO}, abril {ABRIL}")
print(f"na pior hora: março {pico[3]}, abril {pico[4]}")
print("opção                  março  abril  por hora  pico")
for nome, (_, _, por_hora) in OPCOES.items():
    a, b = custo(nome, MARCO), custo(nome, ABRIL)
    if por_hora is None:
        cabe, folga = "cota", "-"
    else:
        cabe = f"{por_hora:.0f}"
        aguenta = por_hora >= max(pico.values())
        folga = "dá" if aguenta else "não dá"
    print(f"{nome:22s} {a:5.0f} {b:6.0f} {cabe:>9s}  {folga}")
api = OPCOES["API, Sonnet 5.5"][1]
for nome in ("servidor do clube", "servidor novo com GPU",
             "GPU alugada, 24 h"):
    empate = f"{OPCOES[nome][0] / api:,.0f}".replace(",", ".")
    print(f"Sonnet empata com {nome}: {empate} msgs/mês")

n = np.linspace(0, 120_000, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for nome, estilo in zip(OPCOES, ["-", "--", ":", "-.", "-"]):
    ax.plot(n / 1000, [custo(nome, x) for x in n], estilo,
            label=nome, linewidth=1.2)
ax.axvspan(ABRIL / 1000, MARCO / 1000, color="#dddddd")
ax.text(MARCO / 1000, 3500, " a temporada", fontsize=7)
ax.set_ylim(0, 3600)
ax.set_xlabel("mil mensagens ao modelo por mês")
ax.set_ylabel("reais por mês")
ax.legend(fontsize=7, frameon=False, loc="center right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("tres_propostas.png", dpi=300)
