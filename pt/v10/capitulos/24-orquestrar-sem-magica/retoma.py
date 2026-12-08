import json

from psycopg.types.json import Jsonb

from assistente import banco
from assistente.agente import agente
from assistente.ferramentas import executa
from assistente.llm import imprime

SISTEMA = """Você é o agente de atendimento ao sócio-torcedor
da Garça Real. Regra: mensalidade em atraso bloqueia o
check-in. Leia cada campo do cadastro: "em_dia": false quer
dizer mensalidade atrasada. Nunca diga que vai fazer algo:
faça, com a ferramenta, e só depois responda, com o número do
chamado, em até duas frases."""
PEDIDO = "Meu check-in sumiu. Sou o sócio 100102."
ID = "atendimento-100102"
db = banco.conecta()
db.execute("CREATE TABLE IF NOT EXISTS execucoes "
           "(id text PRIMARY KEY, mensagens jsonb)")
db.execute("DELETE FROM execucoes WHERE id = %s", (ID,))
db.execute("DROP TABLE IF EXISTS chamados")


def salva(msgs):
    """Grava a conversa do agente depois de cada passo."""
    db.execute("INSERT INTO execucoes VALUES (%s, %s) ON "
               "CONFLICT (id) DO UPDATE SET mensagens = "
               "EXCLUDED.mensagens", (ID, Jsonb(msgs)))


def cai_no_chamado(nome, args):
    """Simula a queda: o processo morre antes do chamado."""
    if nome == "abre_chamado":
        raise RuntimeError("o processo caiu")
    return executa(nome, args)


def mostra(passo, nome, args, resultado):
    imprime(f"  {nome} {args} -> "
            f"{json.dumps(resultado, ensure_ascii=False)}")


ferramentas = ["consulta_socio", "abre_chamado"]
inicio = [{"role": "system", "content": SISTEMA},
          {"role": "user", "content": PEDIDO}]
print("=== primeira execução")
try:
    agente(inicio, ferramentas, executor=cai_no_chamado,
           ao_passo=mostra, salva=salva)
except RuntimeError as e:
    print(f"  !! {e}")

print("=== outro processo, depois")
salvas = db.execute("SELECT mensagens FROM execucoes "
                    "WHERE id = %s", (ID,)).fetchone()[0]
print(f"  retomando com {len(salvas)} mensagens guardadas")
texto, _ = agente(salvas, ferramentas, ao_passo=mostra,
                  salva=salva)
imprime("  " + texto)
