def registra(parametros, metricas, instrucao, erros):
    impressao = hashlib.sha256(
        instrucao.encode()).hexdigest()[:12]
    pasta = Path("tentativas") / impressao
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "instrucao.txt").write_text(instrucao)
    (pasta / "erros.json").write_text(json.dumps(erros))
    linha = {"quando": datetime.now().isoformat(),
             "impressao": impressao, **parametros, **metricas}
    with open("tentativas.jsonl", "a") as f:
        f.write(json.dumps(linha) + "\n")
