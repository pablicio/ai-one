"""Cem rascunhos de março para a Kelly reler a cada semana:
sorteados de uma vez, ou sorteados por assunto, onze de cada.
Mil sorteios de cada jeito mostram quanto cada um erra a taxa
de aprovação do maior e do menor assunto, e a do mês."""
import random
from collections import defaultdict

from dados.trafego import temporada

marco = [m for m in temporada() if m["quando"].month == 3
         and m["rascunho"] != "pessoa"]
aprovou = lambda m: m["rascunho"] == "aprovado"
por_assunto = defaultdict(list)
for m in marco:
    por_assunto[m["assunto"]].append(aprovou(m))
verdade = {a: sum(v) / len(v) for a, v in por_assunto.items()}
peso = {a: len(v) / len(marco)
        for a, v in por_assunto.items()}
maior = max(peso, key=peso.get)
menor = min(peso, key=peso.get)
print(f"maior assunto: {maior} ({peso[maior]:.0%}); menor: "
      f"{menor} ({peso[menor]:.0%})")


def simples(rng):
    grupos = defaultdict(list)
    for m in rng.sample(marco, 99):
        grupos[m["assunto"]].append(aprovou(m))
    return grupos


def por_assunto_11(rng):
    return {a: rng.sample(v, 11)
            for a, v in por_assunto.items()}


def taxa(grupo):
    return sum(grupo) / len(grupo) if grupo else 0.0


rng = random.Random(15)
print("jeito         vazios  erro: maior  menor   mês")
for nome, sorteia in [("simples", simples),
                      ("por assunto", por_assunto_11)]:
    vazio = e_maior = e_menor = e_mes = 0.0
    for _ in range(1000):
        g = sorteia(rng)
        vazio += not g.get(menor)
        e_maior += abs(taxa(g.get(maior)) - verdade[maior])
        e_menor += abs(taxa(g.get(menor)) - verdade[menor])
        mes = sum(peso[a] * taxa(g.get(a)) for a in peso)
        e_mes += abs(mes - sum(peso[a] * verdade[a]
                               for a in peso))
    print(f"{nome:12s} {vazio / 10:6.1f}% "
          f"{e_maior / 10:8.1f} pp {e_menor / 10:5.1f} pp "
          f"{e_mes / 10:4.1f} pp")
