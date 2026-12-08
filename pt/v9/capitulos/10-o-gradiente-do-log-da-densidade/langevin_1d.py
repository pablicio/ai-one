import matplotlib.pyplot as plt
import torch

from capivara.mistura import log_densidade, score


def langevin(x, pesos, ruidos, por_nivel=500):
    for r in ruidos:
        passo = 0.02 * (0.25 + r ** 2)     # maior se borrado
        for _ in range(por_nivel):
            s = score(x, pesos, r)
            z = torch.randn_like(x)
            x = x + passo / 2 * s + passo ** 0.5 * z
    return x


torch.manual_seed(0)
partida = 3 * torch.randn(5000)        # longe de tudo
iguais = langevin(partida, (0.5, 0.5), [0.0])
pesos = (0.8, 0.2)                       # 80% em -2
um_nivel = langevin(partida, pesos, [0.0])
recozido = langevin(partida, pesos, [3, 2, 1, 0.5, 0.2, 0.0])
for nome, x, certo in (("pesos iguais, um nível", iguais, 50),
                       ("80 e 20, um nível", um_nivel, 80),
                       ("80 e 20, recozido", recozido, 80)):
    em_menos_2 = (x < 0).float().mean()
    print(f"{nome:23s} {em_menos_2:6.1%} em -2"
          f" (certo: {certo}%)")

grade = torch.linspace(-4, 4, 400)
certa = log_densidade(grade, pesos).exp()
fig, eixos = plt.subplots(1, 2, figsize=(7, 2.8), sharey=True)
for ax, x, titulo in ((eixos[0], um_nivel, "um nível só"),
                      (eixos[1], recozido, "recozido")):
    ax.hist(x, bins=80, density=True, alpha=0.6)
    ax.plot(grade, certa)
    ax.set_title(titulo)
    ax.set_xlabel("x")
fig.tight_layout()
fig.savefig("langevin_1d.png", dpi=300)
