"""O contrato que todo modelo do assistente cumpre, local ou
na nuvem: recebe a instrução, as mensagens e as ferramentas
no formato do clube e devolve uma Resposta. Trocar de
fornecedor é trocar o adaptador, não o assistente."""
from dataclasses import dataclass, field
from typing import Protocol


@dataclass
class Chamada:                # o modelo pediu uma ferramenta
    nome: str
    argumentos: dict
    id: str = ""


@dataclass
class Resposta:
    texto: str
    chamadas: list[Chamada] = field(default_factory=list)
    lidos: int = 0            # tokens do pedido
    escritos: int = 0         # tokens da resposta
    segundos: float = 0.0


@dataclass
class Ferramenta:             # o formato do clube
    nome: str
    descricao: str
    parametros: dict          # um JSON Schema


class Modelo(Protocol):
    def conversa(self, instrucao: str, mensagens: list[dict],
                 ferramentas: list[Ferramenta] = (),
                 max_tokens: int = 300) -> Resposta: ...
