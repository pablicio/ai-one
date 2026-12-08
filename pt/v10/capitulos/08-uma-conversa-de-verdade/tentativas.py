import time

import httpx
from openai import APIConnectionError, OpenAI

from assistente.llm import SEM_PENSAR, URL


class Instavel(httpx.HTTPTransport):
    """Derruba as primeiras conexões, como um servidor que está
    reiniciando."""
    def __init__(self, falhas):
        super().__init__()
        self.falhas, self.pedidos = falhas, 0

    def handle_request(self, request):
        self.pedidos += 1
        if self.pedidos <= self.falhas:
            raise httpx.ConnectError("servidor fora do ar")
        return super().handle_request(request)


for falhas in (2, 5):
    rede = Instavel(falhas)
    llm = OpenAI(base_url=URL, api_key="local", max_retries=3,
                 http_client=httpx.Client(transport=rede))
    inicio = time.time()
    try:
        r = llm.chat.completions.create(
            model="local", max_tokens=5, extra_body=SEM_PENSAR,
            messages=[{"role": "user", "content": "Oi"}])
        resultado = "respondeu"
    except APIConnectionError:
        resultado = "desistiu"
    print(f"{falhas} falhas: {rede.pedidos} pedidos, "
          f"{resultado} em {time.time() - inicio:.1f} s")
