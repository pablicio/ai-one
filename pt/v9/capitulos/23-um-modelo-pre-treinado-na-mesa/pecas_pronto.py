from capivara.pronto import pecas

tok, texto, unet, vae, agenda = pecas()


def pesos(rede):
    n = sum(p.numel() for p in rede.parameters())
    return f"{n / 1e6:7.1f} milhões"


print(f"tokenizador     {len(tok):7d} pedaços")
print(f"texto (CLIP)    {pesos(texto)}")
print(f"U-Net           {pesos(unet)}")
print(f"VAE             {pesos(vae)}")
print(f"agendador       {type(agenda).__name__}, "
      f"{agenda.config.num_train_timesteps} passos")
print(f"betas           '{agenda.config.beta_schedule}'")
print(f"fator do VAE    {vae.config.scaling_factor}")
