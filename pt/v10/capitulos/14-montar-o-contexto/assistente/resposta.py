"""A resposta com fontes: os trechos achados vão no pedido,
cada um com um rótulo, e o modelo cita o rótulo."""
import re

from assistente.llm import SEM_PENSAR, cliente

NAO_SEI = ("Não encontrei isso no regulamento. O atendimento "
           "ao sócio responde pelo (91) 3000-1919.")
SISTEMA = f"""Você é o assistente do sócio-torcedor do Esporte
Clube Garça Real, de Belém, e responde pelo WhatsApp.

Responda usando somente os trechos abaixo. Depois de cada frase
que usa um trecho, cite o rótulo dele entre colchetes, como
[R19]. Se os trechos não respondem à pergunta, responda
exatamente: "{NAO_SEI}"

Responda em português do Brasil, em até três frases curtas,
sem listas nem negrito. Não invente regras, preços, prazos nem
informações sobre atletas."""


def rotulo(p):
    """R19 para o art. 19, G1 para a 1ª seção do guia, M3
    para o 3º laudo médico."""
    letra = p["documento"][0].upper()
    numero = p["artigo"] or p["id"].rsplit("-", 1)[1]
    return f"{letra}{numero}"


def trechos(pedacos):
    return "\n\n".join(f"[{rotulo(p)}] {p['texto']}"
                       for p in pedacos)


def responde(pergunta, pedacos, max_tokens=150, sistema=None):
    """Devolve a resposta, os ids citados e o uso de tokens."""
    pedido = (f"Trechos:\n\n{trechos(pedacos)}\n\n"
              f"Pergunta: {pergunta}")
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=max_tokens,
        messages=[{"role": "system",
                   "content": sistema or SISTEMA},
                  {"role": "user", "content": pedido}],
        extra_body=SEM_PENSAR)
    texto = r.choices[0].message.content.strip()
    por_rotulo = {rotulo(p): p["id"] for p in pedacos}
    citados = []                 # [R19] ou [R19, R20]
    for grupo in re.findall(r"\[([^\]]+)\]", texto):
        for c in re.findall(r"[RGEM]\d+", grupo):
            pid = por_rotulo.get(c)
            if pid and pid not in citados:
                citados.append(pid)
    return texto, citados, r.usage
