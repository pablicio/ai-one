class FalsoGemini:
    def __init__(self):
        self.models, self.pedido = self, None

    def generate_content(self, **pedido):
        self.pedido = pedido
        chamada = Obj(name="consulta_cadastro",
                      args={"socio": "104233"})
        uso = Obj(prompt_token_count=180,
                  candidates_token_count=12)
        return Obj(text=None, function_calls=[chamada],
                   usage_metadata=uso)
