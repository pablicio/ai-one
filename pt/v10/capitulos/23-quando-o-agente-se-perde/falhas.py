import json
import re

from assistente import banco
from assistente.agente import agente
from assistente.ferramentas import executa
from assistente.llm import imprime

SISTEMA = """Você é o agente de atendimento ao sócio-torcedor
da Garça Real. Use as ferramentas para consultar o cadastro e
abrir chamados. Nunca diga que vai fazer algo: faça, com a
ferramenta, e só depois responda, em até três frases."""
FERRAMENTAS = ["consulta_socio", "abre_chamado"]


def fora_do_ar(nome, args):
    """O sistema caiu: toda ferramenta devolve erro."""
    return {"erro": "sistema fora do ar, tente de novo"}


def repetiu(nome, args, rastro, mensagens):
    """Guarda 1: a mesma chamada pela terceira vez."""
    iguais = [r for r in rastro
              if (r[1], r[2]) == (nome, args)]
    if len(iguais) >= 2:
        return f"{nome} repetida pela terceira vez"


def inventou(nome, args, rastro, mensagens):
    """Guarda 2: um número de sócio que o torcedor não
    escreveu."""
    socio = json.loads(args).get("socio")
    escrito = " ".join(m["content"] for m in mensagens
                       if m["role"] == "user")
    if socio and str(socio) not in re.findall(r"\d+", escrito):
        return f"número de sócio {socio} não veio do torcedor"


def roda(titulo, pergunta, executor=executa, guardas=()):
    print(f"=== {titulo}")
    msgs = [{"role": "system", "content": SISTEMA},
            {"role": "user", "content": pergunta}]
    texto, rastro = agente(msgs, FERRAMENTAS, max_passos=12,
                           guardas=guardas, executor=executor)
    for passo, nome, args, resultado in rastro:
        imprime(f"  {passo:2d}. {nome} {args} -> "
                f"{json.dumps(resultado, ensure_ascii=False)}")
    imprime("  " + texto)
    print(f"  ({len(rastro)} chamadas)\n")


LAÇO = ("Sou o sócio 100102 e meu check-in sumiu. Resolve aí, "
        "por favor.")
SEM_NUMERO = ("Meu check-in do clássico não aparece. Abre um "
              "chamado?")
if __name__ == "__main__":
    banco.conecta().execute("DROP TABLE IF EXISTS chamados")
    roda("tudo fora do ar", LAÇO, fora_do_ar, [repetiu])
    roda("sem o número do sócio, sem guarda", SEM_NUMERO)
    roda("sem o número do sócio, com a guarda", SEM_NUMERO,
         guardas=[inventou])
