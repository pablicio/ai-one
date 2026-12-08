def com_tentativas_v11(chamada, vezes=5, base=1, teto=32):
    for n in range(vezes):
        try:
            return chamada()
        except (APIConnectionError, APITimeoutError):
            if n == vezes - 1:
                raise
            limite = min(teto, base * 2**n)
            time.sleep(random.uniform(0, limite))
