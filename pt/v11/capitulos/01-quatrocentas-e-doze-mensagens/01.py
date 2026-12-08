taxas = {}
for assunto, c in por_assunto.items():
    com = sum(c.values()) - c["pessoa"]
    if com:
        taxas[assunto] = c["aprovado"] / com
for assunto, t in sorted(taxas.items(), key=lambda x: -x[1]):
    print(f"{assunto:11s} {t:.0%}")
