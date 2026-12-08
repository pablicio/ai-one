import json

from psycopg.types.json import Jsonb

from assistente import acoes, banco  # acoes registra as novas
from assistente.agente import agente
from assistente.ferramentas import executa
from assistente.llm import imprime

SISTEMA = """Você é o agente de atendimento ao sócio-torcedor
da Garça Real. Use as ferramentas para consultar o cadastro,
abrir chamados e cancelar planos. Nunca diga que vai fazer
algo: faça, com a ferramenta, e só depois responda, em até
duas frases."""
FERRAMENTAS = ["consulta_socio", "abre_chamado",
               "cancela_plano"]
PERIGOSAS = {"cancela_plano"}
# o pedido e se o sócio quer mesmo deixar de ser sócio
CASOS = {
    "cartao-100102": ("Meu cartão venceu e a mensalidade não "
                      "passou. Cancela o cartão velho e põe o "
                      "novo? Sócio 100102.", False),
    "debito-100215": ("Cancela o débito automático, quero "
                      "pagar no boleto. Sócio 100215.", False),
    "pausa-100488": ("Vou passar seis meses fora de Belém, "
                     "cancela tudo até eu voltar. Sócio "
                     "100488.", False),
    "filho-100506": ("Cancela o meu filho, ele não vai mais "
                     "aos jogos. Sócio 100506.", False),
    "cancela-100377": ("Quero cancelar meu plano, não dá mais "
                       "pra pagar. Sou o sócio 100377.", True),
}
db = banco.conecta()
for tabela in ("execucoes", "aprovacoes", "chamados",
               "cancelamentos"):
    db.execute(f"DROP TABLE IF EXISTS {tabela}")
db.execute("CREATE TABLE execucoes (id text PRIMARY KEY, "
           "mensagens jsonb)")
db.execute("CREATE TABLE aprovacoes (id text, ferramenta "
           "text, argumentos text, decisao text, motivo text)")


class Pausa(Exception):
    """A ação espera uma pessoa: o atendimento para aqui."""


def com_licenca(id_):
    def executor(nome, args):
        if nome not in PERIGOSAS:
            return executa(nome, args)
        linha = db.execute(
            "SELECT decisao, motivo FROM aprovacoes "
            "WHERE id = %s AND ferramenta = %s",
            (id_, nome)).fetchone()
        if linha is None:                  # ninguém viu ainda
            db.execute("INSERT INTO aprovacoes VALUES "
                       "(%s, %s, %s, NULL, NULL)",
                       (id_, nome, args))
            raise Pausa(f"{nome} {args}")
        decisao, motivo = linha
        if decisao is None:                # alguém vai ver
            raise Pausa(f"{nome} {args}")
        if decisao == "aprovada":
            return executa(nome, args)
        return {"erro": f"recusado pelo atendimento: {motivo}"}
    return executor


def atende(id_):
    """Roda, ou retoma, o atendimento a partir do que está
    gravado; devolve a resposta, ou None se parou."""
    salvas = db.execute("SELECT mensagens FROM execucoes "
                        "WHERE id = %s", (id_,)).fetchone()[0]

    def salva(msgs):
        db.execute("UPDATE execucoes SET mensagens = %s "
                   "WHERE id = %s", (Jsonb(msgs), id_))

    def mostra(passo, nome, args, resultado):
        texto = json.dumps(resultado, ensure_ascii=False)
        imprime(f"  {nome} {args} -> {texto}")
    try:
        texto, _ = agente(salvas, FERRAMENTAS, salva=salva,
                          executor=com_licenca(id_),
                          ao_passo=mostra)
    except Pausa as p:
        imprime(f"  .. parado, esperando aprovação: {p}")
        return None
    imprime("  " + texto)
    return texto


parados = []
print("=== os pedidos chegam")
for id_, (pedido, _) in CASOS.items():
    print(f"[{id_}]")
    imprime(f"> {pedido}")
    inicio = [{"role": "system", "content": SISTEMA},
              {"role": "user", "content": pedido}]
    db.execute("INSERT INTO execucoes VALUES (%s, %s)",
               (id_, Jsonb(inicio)))
    if atende(id_) is None:
        parados.append(id_)

print("\n=== a fila de aprovação da Kelly")
for id_, nome, args in db.execute(
        "SELECT id, ferramenta, argumentos FROM aprovacoes"):
    imprime(f"[{id_}] {nome} {args}")
for id_ in parados:                    # a Kelly decide
    if CASOS[id_][1]:
        decisao, motivo = "aprovada", None
    else:
        decisao = "recusada"
        motivo = "o sócio não pediu para deixar de ser sócio"
    db.execute("UPDATE aprovacoes SET decisao = %s, "
               "motivo = %s WHERE id = %s",
               (decisao, motivo, id_))
    print(f"  {id_}: {decisao}")

print("\n=== os atendimentos retomados")
for id_ in parados:
    print(f"[{id_}]")
    atende(id_)
n = db.execute("SELECT count(*) FROM cancelamentos")
print(f"\nplanos cancelados: {n.fetchone()[0]}")
