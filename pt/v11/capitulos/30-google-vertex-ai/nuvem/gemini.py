"""O Gemini no Vertex AI, pelo SDK google-genai, no contrato
do clube. SÓ CÓDIGO: pede um projeto do Google Cloud e as
credenciais padrão (gcloud auth application-default login)."""
import time

from nuvem.contrato import Chamada, Resposta


class Gemini:
    def __init__(self, projeto, regiao, modelo):
        from google import genai
        self.genai = genai
        self.cliente = genai.Client(vertexai=True,
                                    project=projeto,
                                    location=regiao)
        self.modelo = modelo   # o nome do Model Garden

    def conversa(self, instrucao, mensagens, ferramentas=(),
                 max_tokens=300):
        tipos = self.genai.types
        inicio = time.time()
        funcoes = [tipos.FunctionDeclaration(
            name=f.nome, description=f.descricao,
            parameters_json_schema=f.parametros)
            for f in ferramentas]
        config = tipos.GenerateContentConfig(
            system_instruction=instrucao,
            max_output_tokens=max_tokens, temperature=0,
            tools=[tipos.Tool(function_declarations=funcoes)]
            if funcoes else None)
        # o Gemini chama o papel do assistente de "model"
        papel = {"assistant": "model", "user": "user"}
        conteudo = [tipos.Content(
            role=papel[m["role"]],
            parts=[tipos.Part(text=m["content"])])
            for m in mensagens]
        r = self.cliente.models.generate_content(
            model=self.modelo, contents=conteudo,
            config=config)
        chamadas = [Chamada(c.name, dict(c.args))
                    for c in r.function_calls or []]
        uso = r.usage_metadata
        return Resposta(r.text or "", chamadas,
                        uso.prompt_token_count,
                        uso.candidates_token_count,
                        time.time() - inicio)
