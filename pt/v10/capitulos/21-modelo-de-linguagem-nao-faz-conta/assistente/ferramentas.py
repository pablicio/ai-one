"""As ferramentas do assistente: funções de verdade, que o
modelo pede pelo nome e o programa executa."""
import json
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

from assistente import banco
from assistente.pedacos import DOCS

PRECO = {"A": 100.0, "B1": 60.0, "B2": 60.0, "C": 40.0,
         "D": 40.0}


class Ingresso(BaseModel):
    """Calcula o total de ingressos avulsos."""
    setor: Literal["A", "B1", "B2", "C", "D"]
    quantidade: int = Field(ge=1, le=200)
    competicao: Literal["estadual", "serie_c",
                        "copa_do_brasil"] = "estadual"
    socio: bool = Field(False, description="desconto de sócio:"
                        " até 4 ingressos, fora o setor D")
    caravana: bool = Field(False, description="grupo de 20 "
                           "ou mais no mesmo setor")
    meias: int = Field(0, ge=0, description="quantos são "
                       "meia-entrada")


class Socio(BaseModel):
    """Consulta o cadastro de um sócio pelo número."""
    socio: int = Field(ge=100000, le=999999)


class Chamado(BaseModel):
    """Abre um chamado para o atendimento humano."""
    socio: int = Field(ge=100000, le=999999)
    assunto: Literal["check-in", "pagamento", "plano",
                     "dependente", "ingresso", "outro"]
    descricao: str = Field(max_length=300)


def calcula_ingresso(a):
    preco = PRECO[a.setor]
    if a.competicao != "estadual":
        preco *= 1.2                       # art. 23: mais 20%
    if a.caravana and a.quantidade >= 20:  # art. 26
        total = (preco * 0.85 + 2.0) * a.quantidade
        regra = "caravana: 15% de desconto e R$ 2,00 de taxa"
    else:
        meias = min(a.meias, a.quantidade)
        cheios = a.quantidade - meias
        desconto = 0
        if a.socio and a.setor != "D":     # art. 25
            desconto = min(cheios, 4)
        total = (meias * preco / 2 + desconto * preco * 0.7
                 + (cheios - desconto) * preco)
        regra = (f"{meias} meia(s), {desconto} com desconto "
                 f"de sócio, {cheios - desconto} cheio(s)")
    return {"total": round(total, 2), "preco_cheio": preco,
            "regra": regra}


def consulta_socio(a):
    for s in _socios():
        if s["id"] == a.socio:
            return {"socio": s["id"],
                    "primeiro_nome": s["nome"].split()[0],
                    "plano": s["plano"], "em_dia": s["em_dia"],
                    "dependentes": s["dependentes"]}
    return {"erro": f"sócio {a.socio} não encontrado"}


def abre_chamado(a):
    db = banco.conecta()
    db.execute("CREATE TABLE IF NOT EXISTS chamados (n serial,"
               " socio int, assunto text, descricao text)")
    n = db.execute(
        "INSERT INTO chamados (socio, assunto, descricao)"
        " VALUES (%s, %s, %s) RETURNING n",
        (a.socio, a.assunto, a.descricao)).fetchone()[0]
    return {"chamado": n, "situacao": "aberto"}


def _socios(cache=[]):
    if not cache:
        texto = (DOCS / "socios.json").read_text("utf-8")
        cache.extend(json.loads(texto))
    return cache


FERRAMENTAS = {
    "calcula_ingresso": (Ingresso, calcula_ingresso),
    "consulta_socio": (Socio, consulta_socio),
    "abre_chamado": (Chamado, abre_chamado),
}


def esquemas(nomes=FERRAMENTAS):
    """As ferramentas no formato que a API de conversa pede."""
    lista = []
    for nome in nomes:
        modelo = FERRAMENTAS[nome][0]
        lista.append({"type": "function", "function": {
            "name": nome, "description": modelo.__doc__,
            "parameters": modelo.model_json_schema()}})
    return lista


def executa(nome, argumentos):
    """Valida os argumentos e roda a ferramenta; um erro vira
    resposta para o modelo, e não uma exceção."""
    if nome not in FERRAMENTAS:
        return {"erro": f"ferramenta desconhecida: {nome}"}
    modelo, funcao = FERRAMENTAS[nome]
    try:
        return funcao(modelo.model_validate_json(argumentos))
    except ValidationError as e:
        return {"erro": e.errors()[0]["msg"]}
