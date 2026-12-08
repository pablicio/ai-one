def quantas_esperando(db):
    return db.execute(
        "SELECT count(*), "
        "coalesce(extract(epoch FROM now() - min(chegou)), 0) "
        "FROM fila WHERE estado = 'esperando'").fetchone()
