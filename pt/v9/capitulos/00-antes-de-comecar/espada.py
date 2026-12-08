import numpy as np

# um símbolo para cada uma das 20 cores da paleta
SIMBOLO = ".#-=+:o*%%%vVbBgGr~'"

dados = np.load("dados/brutos/sprites.npz")
indices = dados["indices"]
print(indices.shape, indices.dtype)
for linha in indices[18][6:26]:
    print(" ".join(SIMBOLO[i] for i in linha[3:28]))
