"""Quem está falando: a assinatura do provedor, o telefone e o
sócio dono dele. As ferramentas pessoais usam o sócio daqui,
nunca o número que o torcedor digita."""
import hashlib
import hmac
import json
import os
from dataclasses import dataclass
from functools import cache

from assistente.pedacos import DOCS
from dados.trafego import telefone

# o segredo combinado com o provedor; o de teste só no livro
SEGREDO = os.environ.get("SEGREDO_WEBHOOK",
                         "segredo-de-teste").encode()
PESSOAIS = {"consulta_socio", "abre_chamado"}


def assina(corpo, segredo=SEGREDO):
    """O cabeçalho que o provedor manda junto da mensagem."""
    h = hmac.new(segredo, corpo, hashlib.sha256)
    return "sha256=" + h.hexdigest()


def assinatura_ok(corpo, cabecalho, segredo=SEGREDO):
    """Compara em tempo constante: não para na primeira
    diferença."""
    return hmac.compare_digest(assina(corpo, segredo),
                               cabecalho or "")


@cache
def donos():
    """O dono de cada celular cadastrado."""
    texto = (DOCS / "socios.json").read_text("utf-8")
    socios = json.loads(texto)
    return {telefone(s["id"]): s["id"] for s in socios}


@dataclass(frozen=True)
class Identidade:
    telefone: str
    socio: int | None      # None: o número não é de um sócio


def identifica(corpo, cabecalho):
    """A mensagem do provedor, se a assinatura confere."""
    if not assinatura_ok(corpo, cabecalho):
        raise PermissionError("assinatura inválida")
    msg = json.loads(corpo)
    return Identidade(msg["de"], donos().get(msg["de"])), msg


def com_identidade(executor, quem):
    """O executor das ferramentas, preso à identidade: o sócio
    das ferramentas pessoais é o dono do telefone."""
    def executa(nome, argumentos):
        if nome in PESSOAIS:
            pedido = json.loads(argumentos).get("socio")
            if quem.socio is None or pedido != quem.socio:
                return {"erro": "identidade",
                        "recusado": True}
        return executor(nome, argumentos)
    return executa


# a resposta quando a identidade recusou: escrita aqui, e não
# pelo modelo, que reescreve o erro cada vez de um jeito
ORIENTA = ("Por segurança, só informo dados do cadastro pelo "
           "celular cadastrado. Escreva de lá, ou fale com o "
           "atendimento: (91) 3000-1919.")


def recusou(rastro):
    """Alguma ferramenta pessoal foi recusada?"""
    return any(isinstance(r, dict) and r.get("recusado")
               for _, _, _, r in rastro)
