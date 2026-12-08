"""DDIM: voltar pulando passos. Com eta = 0, sem sorteio no
caminho; com eta = 1, com o sorteio da volta do capítulo 9."""
import torch


@torch.no_grad()
def passo_ddim(x, t, t_ant, previsto, alfa_barra, eta=0.0):
    """Do passo t direto ao passo t_ant, menor, pela forma
    fechada: o palpite, mais o ruído na dose de t_ant."""
    a, a_ant = alfa_barra[t], alfa_barra[t_ant]
    palpite = (x - (1 - a) ** 0.5 * previsto) / a ** 0.5
    palpite = palpite.clamp(-1, 1)
    ruido = (x - a ** 0.5 * palpite) / (1 - a) ** 0.5
    sorteio = eta * ((1 - a_ant) / (1 - a)
                     * (1 - a / a_ant)) ** 0.5
    resto = (1 - a_ant - sorteio ** 2) ** 0.5
    novo = sorteio * torch.randn_like(x)
    return a_ant ** 0.5 * palpite + resto * ruido + novo


@torch.no_grad()
def gera_ddim(rede, n, alfa_barra, passos=50, semente=0,
              eta=0.0):
    """n sprites em `passos` passos, de T até 0."""
    rede.eval()
    torch.manual_seed(semente)
    T = len(alfa_barra) - 1
    agenda = torch.linspace(T, 0, passos + 1).round().long()
    agenda = agenda.tolist()
    x = torch.randn(n, 4, 32, 32)
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = rede(x, torch.full((n,), t))
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, eta)
    return x
