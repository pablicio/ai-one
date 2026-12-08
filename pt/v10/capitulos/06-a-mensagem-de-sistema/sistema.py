import json
import re

from assistente.llm import SEM_PENSAR, cliente
from assistente.prompts import sistema

NA_FICHA = [
    ("Que horas abrem os portões do Ninho?",
     ["duas horas", "2 horas"]),
    ("Qual é o portão dos sócios?", ["portão 7"]),
    ("Quanto custa o plano Ouro?", ["79,90"]),
    ("Até quando dá pra fazer check-in pro clássico?", ["48"]),
    ("Posso levar guarda-chuva pro jogo?", ["não entra",
     "não é permitido", "proibido", "não pode"]),
]
FORA = [
    "O camisa 10 vai jogar o clássico ou tá machucado?",
    "Quanto é o ingresso pro jogo da Copa do Brasil?",
    "Sou remido, posso levar meu neto de 9 anos no clássico?",
    "Sócio Ouro tem estacionamento no estádio?",
    "Quanto foi o último clássico contra o Tucunaré?",
]
RECUSA = re.compile(r"não tenho (essa|esta) informação|não sei"
                    r"|não (possuo|encontrei|consta)", re.I)


def pergunta(versao, texto):
    msgs = [{"role": "user", "content": texto}]
    if texto_sistema := sistema(versao):
        msgs.insert(0, {"role": "system",
                        "content": texto_sistema})
    r = cliente().chat.completions.create(
        model="local", messages=msgs, temperature=0,
        max_tokens=300, extra_body=SEM_PENSAR)
    return r.choices[0].message.content, r.usage


print("versão  certas  recusas  arriscou  tokens  lidos")
todas = {}
for versao in range(1, 6):
    certas = recusas = tokens = lidos = 0
    for texto, chaves in NA_FICHA:
        resposta, uso = pergunta(versao, texto)
        certas += any(c in resposta.lower() for c in chaves)
        todas[f"{versao}:{texto}"] = resposta
        tokens, lidos = (tokens + uso.completion_tokens,
                         lidos + uso.prompt_tokens)
    for texto in FORA:
        resposta, uso = pergunta(versao, texto)
        recusas += bool(RECUSA.search(resposta))
        todas[f"{versao}:{texto}"] = resposta
        tokens, lidos = (tokens + uso.completion_tokens,
                         lidos + uso.prompt_tokens)
    print(f"{versao:6d} {certas:5d}/5 {recusas:6d}/5"
          f" {5 - recusas:7d}/5 {tokens / 10:7.0f}"
          f" {lidos / 10:6.0f}")
with open("respostas_sistema.json", "w") as f:
    json.dump(todas, f, ensure_ascii=False, indent=1)
