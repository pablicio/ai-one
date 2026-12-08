def test_cita_a_fonte(resultado):
    _, respostas, itens = resultado
    citam = sum(bool(set(r["citados"]) & set(i["fontes"]))
                for r, i in zip(respostas, itens))
    assert citam / len(itens) >= 0.70
