def limpa(db, manter=2):
    ativa = db.execute("SELECT versao FROM indice_ativo"
                       ).fetchone()[0]
    velhas = [v for (v,) in db.execute(
        "SELECT versao FROM indices ORDER BY criado DESC"
        " OFFSET %s", (manter,))]
    for v in velhas:
        if v != ativa:
            db.execute(f"DROP TABLE pedacos_{v}")
            db.execute("DELETE FROM indices WHERE versao = %s",
                       (v,))
