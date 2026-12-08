import time

import torch

from capivara.unet import UNet


def treino_por_epoca(lado):
    """Mede 5 lotes de 64 e estima uma época de 2.000."""
    rede = UNet()
    opt = torch.optim.Adam(rede.parameters(), lr=1e-3)
    x = torch.randn(64, 4, lado, lado)
    t = torch.randint(1, 1001, (64,))
    inicio = time.time()
    for _ in range(5):
        perda = ((rede(x, t) - x) ** 2).mean()
        opt.zero_grad()
        perda.backward()
        opt.step()
    return (time.time() - inicio) / 5 * 2000 / 64


@torch.no_grad()
def cinquenta_pulos(lado):
    """O tempo de 50 passadas da rede para 16 imagens."""
    rede = UNet()
    x = torch.randn(16, 4, lado, lado)
    inicio = time.time()
    for t in range(1000, 0, -20):
        rede(x, torch.full((16,), t))
    return time.time() - inicio


print("                  pixels 64x64  código 16x16")
p, c = treino_por_epoca(64), treino_por_epoca(16)
print(f"treino, uma época {p:10.0f} s {c:12.0f} s")
p, c = cinquenta_pulos(64), cinquenta_pulos(16)
print(f"16 retratos       {p:10.1f} s {c:12.1f} s")
