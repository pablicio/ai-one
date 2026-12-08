class Chamado(BaseModel):
    assunto: Literal["atleta", "check-in", "dependente",
                     "estadio", "ingresso", "outro",
                     "pagamento", "plano"]
    sentimento: Literal["positivo", "neutro", "negativo"]
    urgente: bool
    socio: int | None
