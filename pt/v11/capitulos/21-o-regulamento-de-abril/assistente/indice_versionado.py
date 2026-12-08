"""O índice com versão: cada conjunto de pedaços ganha uma
impressão digital e uma tabela própria; uma linha diz qual
está ativo, e cada busca lê essa linha. Trocar de índice é
mudar a linha, numa transação."""
import hashlib
import json

from assistente.banco import conecta

PREPARA = """
CREATE TABLE IF NOT EXISTS indices (
    versao text PRIMARY KEY, criado timestamptz DEFAULT now(),
    pedacos int, origem text);
CREATE TABLE IF NOT EXISTS indice_ativo (
    unico bool PRIMARY KEY DEFAULT true CHECK (unico),
    versao text REFERENCES indices)"""


def impressao(pedacos):
    """Doze letras que mudam se qualquer pedaço mudar."""
    conteudo = json.dumps(sorted((p["id"], p["texto"])
                                 for p in pedacos),
                          ensure_ascii=False)
    return hashlib.sha256(conteudo.encode()).hexdigest()[:12]


def constroi(db, pedacos, vetores, origem):
    """Grava uma versão nova ao lado das outras; não ativa."""
    versao = impressao(pedacos)
    tabela = f"pedacos_{versao}"
    db.execute(PREPARA)
    db.execute(f"DROP TABLE IF EXISTS {tabela}")
    dim = len(vetores[0])
    db.execute(f"CREATE TABLE {tabela} (id text PRIMARY KEY,"
               f" texto text, vetor vector({dim}))")
    with db.cursor() as cur, cur.copy(
            f"COPY {tabela} FROM STDIN WITH (FORMAT BINARY)"
    ) as cp:
        cp.set_types(["text", "text", "vector"])
        for p, v in zip(pedacos, vetores):
            cp.write_row([p["id"], p["texto"], v])
    db.execute("INSERT INTO indices (versao, pedacos, origem)"
               " VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
               (versao, len(pedacos), origem))
    return versao


def ativa(db, versao):
    """A troca: uma linha, numa transação."""
    with db.transaction():
        db.execute("INSERT INTO indice_ativo (versao) VALUES"
                   " (%s) ON CONFLICT (unico) DO UPDATE SET"
                   " versao = excluded.versao", (versao,))


def busca(db, vetor, k=3, versao=None):
    """Os k pedaços mais próximos na versão ativa (ou na
    pedida). Devolve a versão usada e os pedaços."""
    if versao is None:
        versao = db.execute("SELECT versao FROM indice_ativo"
                            ).fetchone()[0]
    linhas = db.execute(
        f"SELECT id, texto FROM pedacos_{versao}"
        f" ORDER BY vetor <=> %s LIMIT %s",
        (vetor, k)).fetchall()
    return versao, linhas


__all__ = ["conecta", "impressao", "constroi", "ativa",
           "busca"]
