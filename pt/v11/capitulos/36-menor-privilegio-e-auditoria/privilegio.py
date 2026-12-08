"""Menor privilégio no banco e auditoria: o agente de
estatísticas ganha um usuário que só lê as contagens, com uma
senha que vence em sete dias; cada leitura de laudo vai para
a auditoria; e a auditoria resiste a quem tenta apagá-la."""
import datetime as dt
import secrets

import psycopg

from assistente import auditoria
from assistente.banco import conecta

db = conecta()
# o laboratório começa do zero (e o DROP passa pelo gatilho)
db.execute("""
DROP TABLE IF EXISTS auditoria;
CREATE TABLE IF NOT EXISTS laudos (atleta text, laudo text);
CREATE TABLE IF NOT EXISTS lesoes_por_mes (mes text, n int);
TRUNCATE laudos, lesoes_por_mes;
INSERT INTO laudos VALUES ('zagueiro', 'estiramento');
INSERT INTO lesoes_por_mes VALUES ('março', 4), ('abril', 7)
""")
db.execute(auditoria.CRIA)

# 1. um usuário só para as estatísticas, com prazo
senha = secrets.token_urlsafe(16)        # vai para o cofre
vence = dt.datetime.now(dt.UTC) + dt.timedelta(days=7)
db.execute("""DO $$ BEGIN
  IF EXISTS (SELECT FROM pg_roles
             WHERE rolname = 'estatisticas') THEN
    REVOKE ALL ON lesoes_por_mes FROM estatisticas;
    DROP ROLE estatisticas;
  END IF; END $$""")
prazo = f"{vence:%F %T}+00"
db.execute(f"CREATE ROLE estatisticas LOGIN"
           f" PASSWORD '{senha}' VALID UNTIL '{prazo}'")
db.execute("GRANT SELECT ON lesoes_por_mes TO estatisticas")
agente = psycopg.connect(host="db", dbname="clube",
                         user="estatisticas", password=senha)
soma = agente.execute("SELECT sum(n) FROM lesoes_por_mes")
print("estatísticas lê as contagens:", soma.fetchone()[0])
try:
    agente.execute("SELECT laudo FROM laudos")
except psycopg.errors.InsufficientPrivilege as e:
    erro = str(e).splitlines()[0]
    print("estatísticas lê os laudos:", erro)
agente.close()

# 2. a auditoria de quem viu o laudo
for linha in [("dr.alberto", "leu", "laudo:zagueiro"),
              ("estatisticas", "leu", "lesoes_por_mes"),
              ("davi", "exportou", "laudo:zagueiro"),
              ("kelly", "leu", "cadastro:118342")]:
    auditoria.registra(db, *linha)
viram = db.execute("SELECT quem, acao FROM auditoria WHERE"
                   " alvo = 'laudo:zagueiro' ORDER BY n")
print("quem mexeu no laudo:", viram.fetchall())

# 3. apagar a linha do Davi
try:
    db.execute("DELETE FROM auditoria WHERE quem = 'davi'")
except psycopg.errors.RaiseException as e:
    print("apagar:", str(e).splitlines()[0])

# 4. o dono da tabela desliga a proteção e muda por baixo
gatilho = "TRIGGER so_acrescenta"
db.execute(f"ALTER TABLE auditoria DISABLE {gatilho}")
db.execute("UPDATE auditoria SET quem = 'ninguem'"
           " WHERE quem = 'davi'")
db.execute(f"ALTER TABLE auditoria ENABLE {gatilho}")
print("a corrente quebra na linha:", auditoria.confere(db))
