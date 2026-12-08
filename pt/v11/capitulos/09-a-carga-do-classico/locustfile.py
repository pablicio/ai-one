"""O provedor de mentira, para o Locust: muitos torcedores ao
mesmo tempo mandando mensagens ao webhook, assinadas como o
provedor assinaria."""
import itertools
import json

from locust import HttpUser, constant, task

from assistente.identidade import assina
from dados.trafego import temporada

TEXTOS = itertools.cycle([m["texto"]
                         for m in temporada()[:2000]])
NUMERO = itertools.count()


class Provedor(HttpUser):
    wait_time = constant(0)       # sem pausa entre pedidos

    @task
    def entrega(self):
        corpo = json.dumps({"id": f"carga-{next(NUMERO)}",
                            "de": "+55 91 900000000",
                            "texto": next(TEXTOS)}).encode()
        self.client.post("/webhook", data=corpo, headers={
            "X-Hub-Signature-256": assina(corpo),
            "Content-Type": "application/json"})
