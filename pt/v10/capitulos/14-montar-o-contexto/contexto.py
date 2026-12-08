import time

from assistente.llm import imprime
from assistente.recupera import Busca
from assistente.resposta import responde
from dados.perguntas_kelly import PERGUNTAS

FORA = ["o clube tem loja no shopping?",
        "quanto custa a camisa nova?",
        "tem wifi no estádio?",
        "que horas é o jogo de domingo?",
        "quem é o técnico do time?",
        "posso levar meu cachorro?",
        "quanto foi o último clássico?",
        "quem é o patrocinador da camisa?",
        "o clube vai contratar um centroavante?",
        "vai ter show no intervalo?"]
DENTRO = PERGUNTAS[::2]                 # 30 das 60 da Kelly
busca = Busca()
pedaco = {p["id"]: p for p in busca.pedacos}


def pergunta(q, k):
    achados = [pedaco[i] for i in busca.vetor(q)[:k]]
    return responde(q, achados)


print("trechos  certo  algum  recusa errada  recusa certa"
      "  lidos   s")
for k in (3, 5, 10):
    certo = algum = recusa_errada = recusa_certa = lidos = 0
    inicio = time.time()
    for q, relevantes in DENTRO:
        texto, citados, uso = pergunta(q, k)
        certo += bool(set(citados) & set(relevantes))
        algum += bool(citados)
        recusa_errada += "Não encontrei" in texto
        lidos += uso.prompt_tokens
    for q in FORA:
        texto, _, uso = pergunta(q, k)
        recusa_certa += "Não encontrei" in texto
        lidos += uso.prompt_tokens
    n = len(DENTRO) + len(FORA)
    segundos = (time.time() - inicio) / n
    print(f"{k:7d} {certo:3d}/30 {algum:3d}/30"
          f" {recusa_errada:10d}/30 {recusa_certa:10d}/10"
          f" {lidos / n:6.0f} {segundos:3.0f}")

BENEDITO = ("Sou sócio remido desde 1971. Meu neto de 9 anos "
            "pode entrar comigo pela minha carteirinha no "
            "clássico de domingo?")
texto, citados, _ = pergunta(BENEDITO, 5)
print("\nSeu Benedito:")
imprime(texto)
print("citados:", citados)
