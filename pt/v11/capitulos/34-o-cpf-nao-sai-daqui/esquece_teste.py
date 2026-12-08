"""O pedido de apagamento cumprido, e a prova: dois sócios com
dados em todos os lugares; o primeiro pede para ser esquecido.
Antes e depois, onde cada um aparece."""
import json

from assistente import conversa, fila, trabalhador
from assistente.banco import conecta
from assistente.titular import TABELAS, esquece, onde

TITULAR = {"fone": "+55 91 912345678", "socio": 123456}
OUTRO = {"fone": "+55 91 987654321", "socio": 654321}
ARQUIVOS = ["assistente.log", "rastros.jsonl"]

db = conecta()
for cria in (conversa.CRIA, fila.CRIA, trabalhador.CRIA):
    db.execute(cria)
db.execute("""
CREATE TABLE IF NOT EXISTS memoria (socio int, fato text);
CREATE TABLE IF NOT EXISTS chamados (n serial, socio int,
    assunto text, descricao text);
CREATE TABLE IF NOT EXISTS cancelamentos (socio int,
    motivo text);
CREATE TABLE IF NOT EXISTS esquecidos (socio int,
    quando timestamptz)""")
for p in (TITULAR, OUTRO):           # o teste começa limpo
    for tabela, condicao in TABELAS:
        db.execute(f"DELETE FROM {tabela} WHERE {condicao}",
                   p)
log, ras = (open(a, "w", encoding="utf-8") for a in ARQUIVOS)
with log, ras:
    for n, p in enumerate((TITULAR, OUTRO)):
        corpo = json.dumps({"telefone": p["fone"],
                            "texto": f"sou o {p['socio']}"})
        db.execute("INSERT INTO fila (id, corpo) VALUES"
                   " (%s, %s) ON CONFLICT DO NOTHING",
                   (f"lgpd-{n}", corpo))
        db.execute("INSERT INTO rascunhos (id, texto) VALUES"
                   " (%s, 'Olá!') ON CONFLICT DO NOTHING",
                   (f"lgpd-{n}",))
        for tabela in ("mensagens", "resumos"):
            db.execute(f"INSERT INTO {tabela} (telefone,"
                       " texto) VALUES (%s, 'oi')",
                       (p["fone"],))
        for tabela, coluna in (("memoria", "fato"),
                               ("chamados", "assunto"),
                               ("cancelamentos", "motivo")):
            db.execute(f"INSERT INTO {tabela} (socio,"
                       f" {coluna}) VALUES (%s, 'x')",
                       (p["socio"],))
        log.write(f"atendido {p['fone']}, {p['socio']}\n")
        ras.write(json.dumps({"socio": p["socio"]}) + "\n")

antes = onde(db, TITULAR, ARQUIVOS)
outro_antes = onde(db, OUTRO, ARQUIVOS)
esquece(db, TITULAR, ARQUIVOS)
depois = onde(db, TITULAR, ARQUIVOS)
outro = onde(db, OUTRO, ARQUIVOS)
print("lugar           antes  depois  o outro sócio")
for lugar in antes:
    print(f"{lugar:15s} {antes[lugar]:5d} {depois[lugar]:7d} "
          f"{outro_antes[lugar]:5d} -> {outro[lugar]}")
assert sum(depois.values()) == 0
assert outro == outro_antes
print("esquecida em todos os lugares; o outro, intacto")
