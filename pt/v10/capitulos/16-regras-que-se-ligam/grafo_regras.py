import json
import time

from assistente.grafo import Grafo
from assistente.recupera import Busca
from assistente.resposta import responde


def r(*artigos):
    return {f"regulamento-2026-art{a}" for a in artigos}


# a pergunta, os artigos que ela exige e o que a resposta
# certa tem de conter
VARIOS_PASSOS = [
    ("Sou sócio remido. Meu neto de 9 anos entra comigo no "
     "clássico de domingo?", r(19, 20, 10), ["meia"]),
    ("Sou sócio Ouro e meu filho de 12 anos é meu dependente. "
     "Ele pode ir comigo na cobertura do clássico?",
     r(15, 17, 3), ["sim"]),
    ("Sou sócio Prata. Quanto pago para ir no clássico na "
     "arquibancada descoberta?", r(7, 25, 22), ["28"]),
    ("Somos uma caravana de 25 sócios. Dá para juntar o "
     "desconto de sócio com o de caravana?", r(26, 25),
     ["não"]),
    ("Paguei o boleto atrasado ontem. Consigo fazer check-in "
     "para o clássico de domingo?", r(14, 10),
     ["dois dias", "2 dias"]),
    ("Sou remido. Posso passar meu plano para o meu neto?",
     r(31), ["não"]),
    ("Quanto custa a arquibancada coberta num jogo da Copa do "
     "Brasil, com desconto de sócio?", r(22, 23, 25),
     ["50,40", "50.40"]),
    ("Meu dependente fez 18 anos. Ele pode virar sócio "
     "remido?", r(16, 1), ["não"]),
]
busca = Busca()
inicio = time.time()
grafo = Grafo(busca.pedacos)
remissoes, pares = grafo.arestas()
print(f"grafo: {len(busca.pedacos)} nós, {remissoes} "
      f"remissões, {pares} pares de artigos")
print(f"com 2 conceitos em comum; montado em "
      f"{time.time() - inicio:.2f} s")


def com_grafo(q):
    return grafo.expande(q, busca.vetor(q))


def so_vetor(q):
    return busca.vetor(q)[:6]


metodos = {"vetor": so_vetor, "grafo": com_grafo}
respostas = {}
print("\n            vetor              grafo")
print("pergunta    artigos  certa     artigos  certa")
totais = {m: [0, 0] for m in metodos}
for n, (q, exige, chaves) in enumerate(VARIOS_PASSOS, 1):
    linha = f"{n:8d}"
    for nome, metodo in metodos.items():
        ids = metodo(q)
        cobre = exige <= set(ids)
        achados = [busca.por_id[i] for i in ids]
        texto, _, _ = responde(q, achados)
        certa = any(c in texto.lower() for c in chaves)
        totais[nome][0] += cobre
        totais[nome][1] += certa
        respostas[f"{n} {nome}"] = texto
        achou = f"{len(exige & set(ids))}/{len(exige)}"
        marca = "sim" if certa else "não"
        linha += f" {achou:>10s} {marca:>6s}"
    print(linha)
print()
for nome, (c, k) in totais.items():
    print(f"{nome}: {c}/8 com todos os artigos, {k}/8 certas")
with open("respostas_grafo.json", "w") as f:
    json.dump(respostas, f, ensure_ascii=False, indent=1)
