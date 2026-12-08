"""A porta do site e do aplicativo: a pergunta entra, a
resposta sai em fluxo. É outro serviço, separado do webhook do
WhatsApp, porque o canal é outro e o contrato também."""
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from assistente.fluxo import responde_em_fluxo

app = FastAPI()


class Pergunta(BaseModel):
    texto: str = Field(min_length=1, max_length=500)


@app.post("/pergunta")
def pergunta(p: Pergunta):
    return StreamingResponse(responde_em_fluxo(p.texto),
                             media_type="text/event-stream")
