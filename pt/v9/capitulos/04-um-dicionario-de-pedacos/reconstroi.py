import torch

from capivara.paleta import distintas, fora_da_paleta
from capivara.sprites import carrega, grade, rgba
from capivara.vae import VAE
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices[2400:2408], paleta))
vae, vq = VAE(), VQVAE()
vae.load_state_dict(torch.load("vae.pt"))
vq.load_state_dict(torch.load("vqvae.pt"))
with torch.no_grad():
    media, _ = vae.cod(x).chunk(2, dim=1)
    pelo_vae = vae.dec(media).numpy()
pelo_vq = rgba(vq.reconstroi(x).numpy(), paleta)
certos = (vq.reconstroi(x).numpy() == indices[2400:2408])
print(f"VQ-VAE: {certos.mean():.1%} dos pixels"
      " com a cor certa")
for nome, img in (("Nina", x.numpy()), ("VAE", pelo_vae),
                  ("VQ-VAE", pelo_vq)):
    fora = fora_da_paleta(img, paleta)
    print(f"{nome:7s} {distintas(img):5d} cores, "
          f"{fora:4.0%} fora da paleta")
fileiras = [x, torch.tensor(pelo_vae), torch.tensor(pelo_vq)]
grade(torch.cat(fileiras).numpy(), "reconstroi.png")
