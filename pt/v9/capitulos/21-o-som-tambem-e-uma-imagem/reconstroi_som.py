import soundfile as sf
import torch

from capivara.som import TAXA, espectrograma, filtros_mel
from capivara.som import griffin_lim
from dados.gerar_sons import sons

ondas, tipos = sons()
mel = filtros_mel()
volta_mel = torch.linalg.pinv(mel)              # mel -> Hz


def erro(modulo, onda):
    """O quanto o módulo do som novo difere do original."""
    novo = espectrograma(onda)
    return (novo - modulo).norm() / modulo.norm()


torch.manual_seed(0)
print("som     fase sorteada  Griffin-Lim  via mel")
for nome, i in (("moeda", 0), ("pulo", 200), ("golpe", 400),
                ("passo", 600)):
    onda = torch.tensor(ondas[i])
    modulo = espectrograma(onda)
    n = len(onda)
    sem_volta = griffin_lim(modulo, voltas=0, n=n)
    com_volta = griffin_lim(modulo, voltas=60, n=n)
    de_mel = (volta_mel @ (mel @ modulo)).clamp(min=0)
    via_mel = griffin_lim(de_mel, voltas=60, n=n)
    print(f"{nome:6s} {erro(modulo, sem_volta):13.0%} "
          f"{erro(modulo, com_volta):12.0%} "
          f"{erro(modulo, via_mel):8.0%}")
    if nome == "moeda":
        sf.write("moeda_original.wav", onda.numpy(), TAXA)
        sf.write("moeda_griffin.wav", com_volta.numpy(), TAXA)
        sf.write("moeda_mel.wav", via_mel.numpy(), TAXA)
