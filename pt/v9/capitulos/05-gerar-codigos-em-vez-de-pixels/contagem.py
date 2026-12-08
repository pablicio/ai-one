import torch

from capivara.grades import codifica, desenha
from capivara.sprites import carrega, grade, rgba
from capivara.vqvae import VQVAE

indices, classes, paleta = carrega()
vq = VQVAE()
vq.load_state_dict(torch.load("vqvae.pt"))
seqs = codifica(vq, torch.tensor(rgba(indices, paleta)))
seqs = seqs.reshape(-1, 64)        # cada grade, lida em fila

# conta[a, b]: quantas vezes o verbete b veio logo após o a
conta = torch.zeros(64, 64)
antes, depois = seqs[:, :-1].flatten(), seqs[:, 1:].flatten()
conta.index_put_((antes, depois), torch.ones(len(antes)),
                 accumulate=True)
conta += 0.01                      # nenhum par fica com zero
proxima = conta / conta.sum(1, keepdim=True)
primeira = seqs[:, 0].bincount(minlength=64) / len(seqs)

fundo = seqs.flatten().bincount().argmax().item()
print(f"pares contados: {len(antes)}")
print(f"o verbete mais comum, o fundo: {fundo}")
chance = proxima[fundo, fundo].item()
print(f"depois do fundo, vem fundo de novo: {chance:.0%}")

torch.manual_seed(3)
seq = torch.multinomial(primeira, 16, replacement=True)
seq = seq[:, None]
for _ in range(63):
    p = proxima[seq[:, -1]]        # só o último importa
    seq = torch.cat([seq, torch.multinomial(p, 1)], dim=1)
img = rgba(desenha(vq, seq.reshape(-1, 8, 8)).numpy(), paleta)
grade(img, "contagem.png")
