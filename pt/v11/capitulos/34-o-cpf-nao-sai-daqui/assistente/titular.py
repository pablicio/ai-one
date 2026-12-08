"""Os direitos do titular (LGPD, art. 18): saber onde estão os
dados de uma pessoa e apagá-los de todos os lugares em que o
assistente os guarda. Cada lugar novo do sistema entra nesta
lista, ou o direito vira de mentira."""
from pathlib import Path

# (tabela, condição); %(fone)s e %(socio)s vêm da pessoa
TABELAS = [
    ("rascunhos", "id IN (SELECT id FROM fila"
                  " WHERE corpo->>'telefone' = %(fone)s)"),
    ("fila", "corpo->>'telefone' = %(fone)s"),
    ("mensagens", "telefone = %(fone)s"),
    ("resumos", "telefone = %(fone)s"),
    ("memoria", "socio = %(socio)s"),
    ("chamados", "socio = %(socio)s"),
    ("cancelamentos", "socio = %(socio)s"),
]


def _linhas_com(arquivo, pessoa):
    """As linhas de um arquivo (log ou rastros, um JSON por
    linha) que citam o telefone ou o número de sócio."""
    marcas = (pessoa["fone"], str(pessoa["socio"]))
    texto = Path(arquivo).read_text(encoding="utf-8")
    return [l for l in texto.splitlines()
            if any(m in l for m in marcas)]


def onde(db, pessoa, arquivos):
    """Quantos registros da pessoa há em cada lugar."""
    achados = {}
    for tabela, condicao in TABELAS:
        achados[tabela] = db.execute(
            f"SELECT count(*) FROM {tabela} WHERE {condicao}",
            pessoa).fetchone()[0]
    for a in arquivos:
        achados[Path(a).name] = len(_linhas_com(a, pessoa))
    return achados


def esquece(db, pessoa, arquivos):
    """Apaga a pessoa de todos os lugares, numa transação para
    as tabelas; os arquivos são reescritos sem as linhas
    dela."""
    with db.transaction():
        for tabela, condicao in TABELAS:     # rascunhos antes
            db.execute(f"DELETE FROM {tabela}"
                       f" WHERE {condicao}", pessoa)
    for a in arquivos:
        dela = set(_linhas_com(a, pessoa))
        texto = Path(a).read_text(encoding="utf-8")
        sobra = [l for l in texto.splitlines()
                 if l not in dela]
        Path(a).write_text("\n".join(sobra) + "\n",
                           encoding="utf-8")
    db.execute("INSERT INTO esquecidos (socio, quando) VALUES"
               " (%(socio)s, now())", pessoa)  # só o pedido
