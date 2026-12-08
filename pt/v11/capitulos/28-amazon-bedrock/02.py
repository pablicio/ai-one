class GuardaFalsa(FalsoBedrock):
    def converse(self, **pedido):
        self.pedido = pedido
        texto = [{"text": "Não posso falar disso."}]
        return {"output": {"message": {"role": "assistant",
                                       "content": texto}},
                "usage": {"inputTokens": 50,
                          "outputTokens": 8},
                "stopReason": "guardrail_intervened"}
