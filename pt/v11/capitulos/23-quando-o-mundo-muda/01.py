sorte = random.Random(1)
falsos = []
for _ in range(200):
    dia = sorte.sample(referencia, 300)
    falsos.append(psi(esperada, proporcoes(dia, assuntos)))
falsos.sort()
print(f"percentil 99: {falsos[197]:.3f}")
