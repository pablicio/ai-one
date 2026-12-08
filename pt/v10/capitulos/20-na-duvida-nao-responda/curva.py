import json

import matplotlib.pyplot as plt
import numpy as np
from sentence_transformers import CrossEncoder

from assistente.modelos import pasta
from assistente.pedacos import todos
from dados.gabarito import gabarito
from dados.notas_raimunda import NOTAS

itens = gabarito()
respostas = json.load(open("respostas.json", encoding="utf-8"))
texto = {p["id"]: p["texto"] for p in todos()}


def errada(item, r):
    """Pela palavra-chave: erro é responder o que devia
    recusar, ou responder sem o que a resposta certa contém."""
    if item["recusar"]:
        return True
    return not r["checagens"]["tem a chave"]


def curva(sinal, erros, recusou):
    """Para cada limite: a fração encaminhada (recusou ou
    sinal abaixo do limite) e a fração respondida errada."""
    pontos = []
    for limite in np.quantile(sinal, np.linspace(0, .99, 100)):
        encaminha = recusou | (sinal < limite)
        erram = (erros & ~encaminha).sum() / len(sinal)
        pontos.append((limite, encaminha.mean(), erram))
    return pontos


def tabela(titulo, sinais, erros, recusou, alvos):
    erra = (erros & ~recusou).mean()
    print(f"{titulo}: sem limite, encaminha "
          f"{recusou.mean():.0%} e erra {erra:.1%}")
    print("quanto encaminhar para errar até: "
          + "  ".join(f"{a:.0%}" for a in alvos))
    for nome, sinal in sinais.items():
        pontos = curva(sinal, erros, recusou)
        linha = f"  {nome:23s}"
        for alvo in alvos:
            ok = [p for p in pontos if p[2] <= alvo]
            _, enc, _ = min(ok, key=lambda p: p[1])
            linha += f" {enc:5.0%}"
        print(linha)
    return pontos


recusou = np.array([r["recusou"] for r in respostas])
erros = np.array([errada(i, r)
                  for i, r in zip(itens, respostas)])
leitor = CrossEncoder(pasta("BAAI/bge-reranker-v2-m3"),
                      device="cpu")
sinais = {
    "cosseno da busca":
        np.array([r["nota_busca"] for r in respostas]),
    "nota do cross-encoder": leitor.predict(
        [(r["pergunta"], texto[r["achados"][0]])
         for r in respostas]),
}
fig, ax = plt.subplots(figsize=(6, 3.6))
for nome, sinal in sinais.items():
    pontos = curva(sinal, erros, recusou)
    ax.plot([p[1] for p in pontos], [p[2] for p in pontos],
            label=nome)
tabela("pela palavra-chave, 300", sinais, erros, recusou,
       (0.06, 0.04, 0.02))

# a mesma conta nas 100 que a Dona Raimunda corrigiu
a = sorted(NOTAS)
humanos = np.array([NOTAS[i] == "errada" for i in a])
print()
tabela("pela Dona Raimunda, 100",
       {n: s[a] for n, s in sinais.items()},
       humanos, recusou[a], (0.10, 0.06, 0.02))

ax.axhline(0.02, color="C3", linestyle="--", linewidth=1)
ax.set_xlabel("fração encaminhada ao atendimento")
ax.set_ylabel("fração respondida errada")
ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
ax.yaxis.set_major_formatter(lambda y, _: f"{y:.0%}")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig("curva.png", dpi=300)
