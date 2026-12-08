import time

from assistente.conversa import Conversa
from assistente.llm import imprime, responde
from assistente.prompts import sistema

TELEFONE = "+55 93 90000-0001"              # inventado
MENSAGENS = [
    "Boa tarde! Aqui é a Priscila, da caravana Garça Tapajós, "
    "de Santarém.",
    "A gente quer ir no clássico de 7 de março. Somos 25.",
    "Quanto fica o ingresso do setor C pra caravana?",
    "E se forem 30 em vez de 25, muda alguma coisa?",
    "Tem onde estacionar o ônibus?",
    "Então me confirma: quanto fica pros 30, e a que horas a "
    "gente tem que chegar no portão?",
]

conversa = Conversa(TELEFONE, sistema(5), limite=700)
conversa.esquece()                      # começa do zero
for i, mensagem in enumerate(MENSAGENS, 1):
    if i == 4:                          # o processo reinicia
        conversa = Conversa(TELEFONE, sistema(5), limite=700)
    inicio = time.time()
    resposta, primeiro = conversa.responde(mensagem)
    total = time.time() - inicio
    imprime(f"[{i}] Priscila: {mensagem}")
    imprime("    " + resposta)
    print(f"    (1º pedaço: {primeiro:.1f} s; fim: {total:.1f}"
          f" s; {conversa.tamanho()} tokens"
          + ("; resumo)" if conversa.resumo else ")"))

print("\nA mensagem 4 sozinha, sem o histórico:")
sozinha = [{"role": "system", "content": sistema(5)},
           {"role": "user", "content": MENSAGENS[3]}]
resposta, _ = responde(sozinha, temperature=0, max_tokens=200)
imprime("    " + resposta)
print("\nO resumo guardado:")
imprime("    " + (conversa.resumo or "(nenhum)"))
