from capivara.paleta import distintas
from capivara.sprites import carrega, rgba

indices, classes, paleta = carrega()
a, b = rgba(indices[[18, 26]], paleta)
m = (a + b) / 2
for nome, img in (("espada 18", a), ("espada 26", b),
                  ("a média", m)):
    print(f"{nome:10s} {distintas(img[None]):3d} cores")


def custo(c):
    """Erro quadrático somado contra as duas espadas."""
    return ((c - a) ** 2).sum() + ((c - b) ** 2).sum()


for nome, c in (("a 18", a), ("a 26", b), ("a média", m)):
    print(f"responder {nome:8s} custa {custo(c):5.1f}")
