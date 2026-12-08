import torch

from capivara.difusao import (agenda_cosseno, agenda_linear,
                              de_difusao, para_difusao, pula)
from capivara.sprites import carrega, grade, rgba

indices, classes, paleta = carrega()
x0 = para_difusao(torch.tensor(rgba(indices[3:4], paleta)))
torch.manual_seed(1)
ruido = torch.randn_like(x0)       # o mesmo ruído nas duas
passos = range(0, 1000, 100)       # 0, 100, ..., 900
fileiras = []
for agenda in (agenda_linear(), agenda_cosseno()):
    for t in passos:
        fileiras.append(pula(x0, t, agenda, ruido))
img = de_difusao(torch.cat(fileiras)).numpy()
grade(img, "escada.png", colunas=10)
