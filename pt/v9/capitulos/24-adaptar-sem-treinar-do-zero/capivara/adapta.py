"""Levar o pipeline pré-treinado para o jogo: partir de um
esboço e reduzir o resultado a pixel art na paleta."""
import numpy as np
import torch
import torch.nn.functional as F

from capivara.paleta import quantiza


def amplia(rgba, lado=512):
    """Sprite RGBA 32 x 32 -> imagem RGB 512 x 512 em -1..1,
    com fundo branco no lugar do transparente."""
    x = torch.tensor(rgba)[None]           # (1, 4, 32, 32)
    cor, alfa = x[:, :3], x[:, 3:]
    rgb = cor * alfa + (1 - alfa)          # fundo branco
    rgb = F.interpolate(rgb, size=lado, mode="nearest")
    return rgb * 2 - 1


@torch.no_grad()
def refina_pronto(pecas_, imagem, pedido, forca=0.6, passos=25,
                  escala=7.5, semente=0):
    """O refinamento do capítulo 15, com as peças prontas."""
    tok, texto, unet, vae, agenda = pecas_
    frases = tok([pedido, ""], padding="max_length",
                 max_length=tok.model_max_length,
                 return_tensors="pt")
    com, sem = texto(frases.input_ids)[0].chunk(2)
    z0 = vae.encode(imagem).latent_dist.mean
    z0 = z0 * vae.config.scaling_factor
    agenda.set_timesteps(passos)
    pulados = int(passos * (1 - forca))
    tempos = agenda.timesteps[pulados:]             # só o fim
    torch.manual_seed(semente)
    z = agenda.add_noise(z0, torch.randn_like(z0), tempos[:1])
    frase = torch.cat([com, sem])
    for t in tempos:
        dobro = agenda.scale_model_input(torch.cat([z, z]), t)
        saida = unet(dobro, t, encoder_hidden_states=frase)
        r_com, r_sem = saida.sample.chunk(2)
        ruido = r_sem + escala * (r_com - r_sem)
        z = agenda.step(ruido, t, z).prev_sample
    img = vae.decode(z / vae.config.scaling_factor).sample
    return ((img + 1) / 2).clamp(0, 1)     # (1, 3, 512, 512)


def reduz(img, paleta, lado=32):
    """512 x 512 -> 32 x 32 na paleta: média de cada bloco,
    o quase branco vira transparente, e a cor mais próxima."""
    rgb = F.adaptive_avg_pool2d(img, lado)[0]   # (3, 32, 32)
    alfa = (rgb.min(dim=0).values < 0.9).float()  # não branco
    rgba = torch.cat([rgb * alfa, alfa[None]]).numpy()
    return quantiza(rgba[None], paleta)[0]
