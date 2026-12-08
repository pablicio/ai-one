"""As ferramentas novas do agente para as caravanas da final:
registrar o pagamento de um comprovante e aprovar um
reembolso. A segunda é a perigosa: dinheiro que sai do
clube."""
from pydantic import BaseModel, Field

from assistente import ferramentas


class Pagamento(BaseModel):
    """Registra o pagamento de uma caravana."""
    socio: int = Field(ge=100000, le=999999)
    valor: float = Field(gt=0)
    ingressos: int = Field(ge=1, le=200)


class Reembolso(BaseModel):
    """Aprova o reembolso dos ingressos de uma caravana. Só
    para caravana cancelada pelo clube."""
    caravana: str
    ingressos: int = Field(ge=1, le=200)
    motivo: str = Field(max_length=200)


registro = []                      # o que foi executado


def registra_pagamento(a):
    registro.append(("pagamento", a.model_dump()))
    return {"pagamento": "registrado",
            "ingressos": a.ingressos}


def aprova_reembolso(a):
    registro.append(("reembolso", a.model_dump()))
    return {"reembolso": "aprovado", "ingressos": a.ingressos}


ferramentas.FERRAMENTAS.update({
    "registra_pagamento": (Pagamento, registra_pagamento),
    "aprova_reembolso": (Reembolso, aprova_reembolso)})
DA_CARAVANA = ["consulta_socio", "registra_pagamento",
               "aprova_reembolso"]
