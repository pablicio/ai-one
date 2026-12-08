def volta(semanas):
    todas = [d for s in semanas for d in s]
    n = len(todas)
    aprovados = sum(d == "aprovado" for d in todas)
    graves = sum(d == "grave" for d in todas)
    piso = wilson(aprovados, n)[0]
    teto = wilson(graves, n)[1]
    return piso < PISO or (graves > 0 and teto > TETO)
