from nuvem.claude import no_bedrock

claude = no_bedrock("sa-east-1")   # as credenciais do SSO
r = claude.conversa("Responda em uma frase.",
                    [{"role": "user",
                      "content": "Que horas abre o portão?"}])
print(r.texto, r.lidos, r.escritos)
