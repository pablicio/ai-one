"""O ferramental da Nina: da planilha de itens à fila de
curadoria, e da curadoria ao editor de sprites."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.memoria import vizinhos
from capivara.orienta import Orientada
from capivara.paleta import quantiza
from capivara.procedencia import grava, le, registra
from capivara.sprites import CLASSES


def semente(texto):
    """Um número fixo para cada texto, em qualquer máquina."""
    codigo = hashlib.sha256(texto.encode()).hexdigest()
    return int(codigo[:8], 16)


def produz(rede, planilha, nina, paleta, pasta, pesos):
    """Para cada item: um lote com a semente do nome, o teste
    de memória e o registro de cada candidato."""
    for linha in planilha:
        classe = CLASSES.index(linha["classe"])
        n, s = int(linha["quantos"]), semente(linha["item"])
        classes = torch.full((n,), classe)
        pedido = Orientada(rede, classes, 2.5)
        x = gera_ddim(pedido, n, agenda_cosseno(), 50, s,
                      eta=1.0)
        lote = quantiza(de_difusao(x).numpy(), paleta)
        _, quanto = vizinhos(lote, nina)
        for k, sprite in enumerate(lote):
            copia = quanto[k] >= 0.9           # a regra 3
            registra(pasta, sprite, paleta, {
                "item": linha["item"], "semente": s,
                "posicao": k, "pesos": pesos,
                "parecido": f"{quanto[k]:.3f}",
                "estado": "bloqueado" if copia else "na fila"})


def le_registro(pasta):
    caminho = Path(pasta) / "registro.csv"
    with open(caminho, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def decide(pasta, marcas):
    """Aplica as marcas da Nina; o que ela não marcou na fila
    vira descartado."""
    linhas = le_registro(pasta)
    for linha in linhas:
        chave = (linha["item"], int(linha["posicao"]))
        if linha["estado"] == "na fila":
            linha["estado"] = marcas.get(chave, "descartado")
    with open(Path(pasta) / "registro.csv", "w", newline="",
              encoding="utf-8") as f:
        escreve = csv.DictWriter(f, fieldnames=list(linhas[0]))
        escreve.writeheader()
        escreve.writerows(linhas)
    return linhas


def exporta(pasta, linhas, paleta, destino):
    """Os aprovados e os para ajustar, numa folha de sprites
    indexada e num índice que o editor lê."""
    servem = ("aprovado", "ajustar")
    escolhidos = [linha for linha in linhas
                  if linha["estado"] in servem]
    folha = np.zeros((32, 32 * len(escolhidos)), np.uint8)
    indice = {}
    for k, linha in enumerate(escolhidos):
        arquivo = Path(pasta) / f"{linha['impressao']}.png"
        sprite, _ = le(arquivo)
        folha[:, 32 * k:32 * (k + 1)] = sprite
        nome = f"{linha['item']} {linha['posicao']}"
        indice[nome] = {"x": 32 * k, "y": 0,
                        "estado": linha["estado"],
                        "impressao": linha["impressao"]}
    destino = Path(destino)
    destino.parent.mkdir(exist_ok=True)
    grava(folha, paleta, destino.with_suffix(".png"))
    with open(destino.with_suffix(".json"), "w",
              encoding="utf-8") as f:
        json.dump(indice, f, ensure_ascii=False, indent=1)
    return indice
