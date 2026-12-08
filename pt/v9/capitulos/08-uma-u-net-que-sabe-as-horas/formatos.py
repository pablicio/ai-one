import torch

from capivara.unet import UNet

rede = UNet()
partes = ["entrada", "desce1", "reduz1", "desce2", "reduz2",
          "meio", "amplia2", "sobe2", "amplia1", "sobe1",
          "saida"]


def anota(nome):
    def gancho(modulo, entra, sai):
        n = sum(p.numel() for p in modulo.parameters())
        pesos = f"{n:,}".replace(",", ".")
        formato = str(tuple(sai.shape))
        print(f"{nome:8s} {formato:18s} {pesos:>9s}")
    return gancho


for nome in partes:
    getattr(rede, nome).register_forward_hook(anota(nome))
print("parte    formato da saída   parâmetros")
with torch.no_grad():
    rede(torch.randn(1, 4, 32, 32), torch.tensor([500]))
total = sum(p.numel() for p in rede.parameters())
print(f"total: {total:,}".replace(",", "."))
