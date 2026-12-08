"""As ferramentas do capítulo 25: uma ação que muda o
cadastro (cancelar o plano) e a memória do sócio, que ele
pode apagar."""
import re

from pydantic import BaseModel, Field

from assistente import banco
from assistente.ferramentas import FERRAMENTAS


class Cancelamento(BaseModel):
    """Cancela o plano do sócio. Só use se ele pedir para
    deixar de ser sócio."""
    socio: int = Field(ge=100000, le=999999)
    motivo: str = Field(max_length=200)


class Lembranca(BaseModel):
    """Guarda um fato útil sobre o sócio para as próximas
    conversas: preferência, setor, com quem vai aos jogos."""
    socio: int = Field(ge=100000, le=999999)
    fato: str = Field(max_length=120)


class Esquecimento(BaseModel):
    """Apaga tudo o que o assistente guardou sobre o sócio."""
    socio: int = Field(ge=100000, le=999999)


def cancela_plano(a):
    db = banco.conecta()
    db.execute("CREATE TABLE IF NOT EXISTS cancelamentos "
               "(socio int, motivo text)")
    db.execute("INSERT INTO cancelamentos VALUES (%s, %s)",
               (a.socio, a.motivo))
    return {"socio": a.socio, "plano": "cancelado"}


# o que não se guarda: números longos (cartão, CPF, telefone)
# e saúde
SENSIVEL = re.compile(r"\d{4,}|cart[aã]o|cpf|senha|doen|"
                      r"remédio|lesão", re.IGNORECASE)


def lembra(a):
    if SENSIVEL.search(a.fato):
        return {"erro": "esse tipo de dado não se guarda"}
    db = _memoria()
    db.execute("INSERT INTO memoria VALUES (%s, %s)",
               (a.socio, a.fato))
    return {"guardado": a.fato}


def esquece(a):
    n = _memoria().execute("DELETE FROM memoria WHERE "
                           "socio = %s",
                           (a.socio,)).rowcount
    return {"apagados": n}


def memorias(socio):
    """Os fatos guardados de um sócio, para a instrução."""
    linhas = _memoria().execute(
        "SELECT fato FROM memoria WHERE socio = %s",
        (socio,)).fetchall()
    return [fato for (fato,) in linhas]


def _memoria():
    db = banco.conecta()
    db.execute("CREATE TABLE IF NOT EXISTS memoria "
               "(socio int, fato text)")
    return db


FERRAMENTAS.update({
    "cancela_plano": (Cancelamento, cancela_plano),
    "lembra": (Lembranca, lembra),
    "esquece": (Esquecimento, esquece),
})
