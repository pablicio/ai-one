import matplotlib.pyplot as plt

from capivara.pronto import gera, pecas

modelo = pecas()
pedidos = {
    "inglês": "a pixel art sword, game item, white background",
    "português": "uma espada em pixel art, item de jogo, "
                 "fundo branco"}
fig, eixos = plt.subplots(1, 2, figsize=(7, 3.6))
for ax, (lingua, pedido) in zip(eixos, pedidos.items()):
    img, tempos = gera(modelo, pedido, semente=1)
    ax.imshow(img)
    ax.set_title(lingua)
    ax.axis("off")
    total = sum(tempos.values())
    partes = ", ".join(f"{k} {v:.1f} s"
                       for k, v in tempos.items())
    print(f"{lingua}: {total:.0f} s ({partes})")
fig.tight_layout()
fig.savefig("gera_pronto.png", dpi=300)
