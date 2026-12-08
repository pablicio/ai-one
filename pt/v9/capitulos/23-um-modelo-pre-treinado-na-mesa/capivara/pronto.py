"""O pipeline pré-treinado, aberto peça por peça. Ele mora no
volume de cache; HF_HOME diz onde, e nada é baixado aqui."""
import os
import time

import torch
from diffusers import AutoencoderKL, PNDMScheduler
from diffusers import UNet2DConditionModel
from huggingface_hub import try_to_load_from_cache
from transformers import CLIPTextModel, CLIPTokenizer

NOME = "nota-ai/bk-sdm-tiny"


def pasta():
    """A pasta do modelo no cache."""
    indice = try_to_load_from_cache(NOME, "model_index.json")
    return os.path.dirname(indice)


def pecas():
    """As quatro peças e o agendador, em float32 para a CPU."""
    raiz = pasta()

    def carrega(classe, sub):
        peca = classe.from_pretrained(raiz, subfolder=sub,
                                      variant="fp16")
        return peca.float().eval()
    tok = CLIPTokenizer.from_pretrained(raiz,
                                        subfolder="tokenizer")
    texto = carrega(CLIPTextModel, "text_encoder")
    unet = carrega(UNet2DConditionModel, "unet")
    vae = carrega(AutoencoderKL, "vae")
    agenda = PNDMScheduler.from_pretrained(
        raiz, subfolder="scheduler")
    return tok, texto, unet, vae, agenda


@torch.no_grad()
def gera(pecas_, pedido, passos=25, escala=7.5, lado=512,
         semente=0, agenda=None):
    """Texto -> imagem, com o tempo gasto em cada peça."""
    tok, texto, unet, vae, padrao = pecas_
    agenda = agenda or padrao
    tempos = {}
    inicio = time.time()
    frases = tok([pedido, ""], padding="max_length",
                 max_length=tok.model_max_length,
                 return_tensors="pt")
    com, sem = texto(frases.input_ids)[0].chunk(2)
    tempos["texto"] = time.time() - inicio

    inicio = time.time()
    torch.manual_seed(semente)
    z = torch.randn(1, 4, lado // 8, lado // 8)
    agenda.set_timesteps(passos)
    z = z * agenda.init_noise_sigma
    for t in agenda.timesteps:
        dobro = agenda.scale_model_input(torch.cat([z, z]), t)
        frase = torch.cat([com, sem])
        saida = unet(dobro, t, encoder_hidden_states=frase)
        ruido = saida.sample
        r_com, r_sem = ruido.chunk(2)
        ruido = r_sem + escala * (r_com - r_sem)  # cap. 14
        z = agenda.step(ruido, t, z).prev_sample
    tempos["U-Net"] = time.time() - inicio

    inicio = time.time()
    img = vae.decode(z / vae.config.scaling_factor).sample
    tempos["VAE"] = time.time() - inicio
    img = ((img[0] + 1) / 2).clamp(0, 1).permute(1, 2, 0)
    return img.numpy(), tempos
