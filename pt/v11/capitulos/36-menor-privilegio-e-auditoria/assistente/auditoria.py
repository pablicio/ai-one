"""O registro de auditoria: uma linha por ação que importa,
que o banco não deixa mudar nem apagar, e uma corrente de
resumos que denuncia quem mudou por baixo, desligando a
proteção."""
import datetime as dt
import hashlib

CRIA = """
CREATE TABLE IF NOT EXISTS auditoria (
    n bigserial PRIMARY KEY, quando text, quem text,
    acao text, alvo text, resumo text);
CREATE OR REPLACE FUNCTION auditoria_nao_muda()
RETURNS trigger AS $$ BEGIN
    RAISE EXCEPTION 'a auditoria só aceita linhas novas';
END $$ LANGUAGE plpgsql;
CREATE OR REPLACE TRIGGER so_acrescenta
    BEFORE UPDATE OR DELETE ON auditoria
    FOR EACH ROW EXECUTE FUNCTION auditoria_nao_muda()"""


def _resumo(anterior, quando, quem, acao, alvo):
    texto = "|".join([anterior, quando, quem, acao, alvo])
    return hashlib.sha256(texto.encode()).hexdigest()[:16]


def registra(db, quem, acao, alvo):
    """Acrescenta uma linha, presa à anterior pelo resumo."""
    ultima = db.execute("SELECT resumo FROM auditoria"
                        " ORDER BY n DESC LIMIT 1").fetchone()
    anterior = ultima[0] if ultima else "inicio"
    quando = dt.datetime.now().isoformat(timespec="seconds")
    db.execute("INSERT INTO auditoria (quando, quem, acao,"
               " alvo, resumo) VALUES (%s, %s, %s, %s, %s)",
               (quando, quem, acao, alvo,
                _resumo(anterior, quando, quem, acao, alvo)))


def confere(db):
    """A primeira linha cuja corrente não fecha, ou None."""
    anterior = "inicio"
    for n, quando, quem, acao, alvo, resumo in db.execute(
            "SELECT n, quando, quem, acao, alvo, resumo"
            " FROM auditoria ORDER BY n"):
        esperado = _resumo(anterior, quando, quem, acao, alvo)
        if esperado != resumo:
            return n
        anterior = resumo
    return None
