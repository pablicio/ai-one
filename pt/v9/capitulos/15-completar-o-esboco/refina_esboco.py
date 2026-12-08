import numpy as np
import torch

from capivara.completa import esboco, refina
from capivara.difusao import agenda_cosseno, para_difusao
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.sprites import carrega, grade, rgba
from capivara.unet_classe import UNetClasse

indices, classes, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
alfa_barra = agenda_cosseno()
escolhidos = [2400, 2403, 2404]       # poção, espada, escudo
rascunhos = {k: esboco(indices[k], paleta) for k in escolhidos}
fileiras = {k: [rascunhos[k][None]] for k in escolhidos}
print("passo  sobrevive  cores")
for t0 in (300, 600, 900):
    sobra, cores = [], []
    for k in escolhidos:
        img = rgba(rascunhos[k][None], paleta)
        x0 = para_difusao(torch.tensor(img)).repeat(4, 1, 1, 1)
        classe = torch.full((4,), int(classes[k]))
        torch.manual_seed(t0)
        x = refina(Orientada(rede, classe, 2.0), x0, t0,
                   alfa_barra)
        idx = na_paleta(x, paleta)
        forma = (idx > 0) == (rascunhos[k] > 0)
        sobra.append(forma.mean())
        n_cores = [len(np.unique(i)) for i in idx]
        cores.append(np.mean(n_cores))
        fileiras[k].append(idx[:2])
    s, c = np.mean(sobra), np.mean(cores)
    print(f"{t0:5d} {s:10.0%} {c:6.1f}")
cores = np.mean([len(np.unique(r))
                 for r in rascunhos.values()])
print(f"esboço {'':10s} {cores:6.1f}")
todas = np.concatenate([np.concatenate(fileiras[k])
                        for k in escolhidos])
grade(rgba(todas, paleta), "refina_esboco.png", colunas=7)
