from nuvem.claude import no_vertex
from nuvem.gemini import Gemini

for modelo in (no_vertex("garca-desafio", "us-east5"),
               Gemini("garca-desafio", "southamerica-east1",
                      "gemini-2.5-flash")):
    pergunta = {"role": "user",
                "content": "Que horas abre o portão?"}
    r = modelo.conversa("Responda em uma frase.", [pergunta])
    print(r.texto, r.lidos, r.escritos)
