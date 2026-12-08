"""Mensagens de torcedores no WhatsApp do clube, com o rótulo
que a Kelly daria a cada uma. Inventadas, com semente fixa."""
import random

# (assunto, sentimento, urgente, molde); {n} é o nº do sócio
MOLDES = [
    ("check-in", "neutro", False,
     "boa tarde, como faço check-in pro jogo de domingo?"),
    ("check-in", "negativo", True,
     "o check-in não abre no app e o jogo é HOJE, sócio {n}"),
    ("check-in", "negativo", True,
     "égua, meu check-in tá bloqueado e eu paguei ontem!! "
     "{n}"),
    ("check-in", "neutro", False,
     "até que horas posso fazer check-in pro clássico?"),
    ("check-in", "negativo", False,
     "fiz check-in e não fui, agora não consigo mais, pq?"),
    ("ingresso", "neutro", False,
     "quanto ta o ingresso da arquibancada coberta?"),
    ("ingresso", "neutro", False,
     "vcs vendem ingresso pra caravana? somos 25 de Santarém"),
    ("ingresso", "positivo", False,
     "quero comprar 4 ingressos com desconto de sócio, sou "
     "o {n}, valeu!"),
    ("ingresso", "negativo", True,
     "comprei meia e na catraca disseram que não vale, tô "
     "na porta do estádio agora"),
    ("plano", "neutro", False,
     "qual a diferença do plano ouro pro garça real?"),
    ("plano", "positivo", False,
     "quero virar sócio! qual plano dá direito ao clássico?"),
    ("plano", "negativo", False,
     "quero cancelar meu plano, não aguento mais esse time"),
    ("plano", "neutro", False,
     "dá pra trocar do prata pro ouro no meio do ano? {n}"),
    ("pagamento", "negativo", False,
     "me cobraram duas vezes a mensalidade de março, sócio "
     "{n}"),
    ("pagamento", "neutro", False,
     "posso pagar a mensalidade no pix?"),
    ("pagamento", "negativo", True,
     "paguei o boleto e o jogo é amanhã, vai liberar a "
     "tempo?"),
    ("dependente", "neutro", False,
     "como coloco meu filho de 10 anos como dependente?"),
    ("dependente", "neutro", False,
     "meu dependente fez 18, o que acontece com ele? {n}"),
    ("dependente", "positivo", False,
     "o moleque entra comigo? é o primeiro jogo dele kkk"),
    ("estadio", "neutro", False,
     "que horas abre o portão do Ninho?"),
    ("estadio", "neutro", False,
     "tem lugar pra cadeirante no setor coberto?"),
    ("estadio", "negativo", False,
     "o bar do setor C nunca tem nada, que vergonha"),
    ("estadio", "neutro", False,
     "guarda-chuva entra?"),
    ("atleta", "neutro", False,
     "o camisa 10 joga domingo?"),
    ("atleta", "negativo", False,
     "por que o professor tirou o 9 no intervalo?? ridículo"),
    ("atleta", "positivo", False,
     "parabéns ao goleiro, salvou a gente!! ❤️"),
    ("outro", "positivo", False,
     "VAMO GARÇAAAA ❤️🤍"),
    ("outro", "neutro", False,
     "vcs tem loja oficial no shopping?"),
    ("outro", "negativo", False,
     "o site de vcs vive fora do ar"),
]
# a rota de cada molde, na mesma ordem: "fixo" é a resposta com
# o regulamento; "agente", a que precisa de ferramenta (conta,
# cadastro, chamado); "pessoa", o que não tem resposta
# automática (reclamação, elogio, urgência no portão)
ROTAS = ["fixo", "agente", "agente", "fixo", "fixo",
         "fixo", "fixo", "agente", "pessoa",
         "fixo", "fixo", "agente", "agente",
         "agente", "fixo", "fixo",
         "fixo", "fixo", "fixo",
         "fixo", "fixo", "pessoa", "fixo",
         "fixo", "pessoa", "pessoa",
         "pessoa", "fixo", "pessoa"]
ASSUNTOS = sorted({m[0] for m in MOLDES})
INICIOS = ["", "", "", "oi ", "bom dia, ", "eae ", "olá, "]


def mensagens(n=100, semente=1919):
    """Lista de n dicionários: texto e os rótulos."""
    rng = random.Random(semente)
    lista = []
    for _ in range(n):
        escolhido = rng.choice(MOLDES)
        assunto, sentimento, urgente, molde = escolhido
        socio = rng.randint(100000, 137999)
        texto = rng.choice(INICIOS) + molde.format(n=socio)
        if rng.random() < 0.3:
            texto = texto.lower().replace("?", "")
        lista.append({"texto": texto, "assunto": assunto,
                      "sentimento": sentimento,
                      "urgente": urgente,
                      "socio": (socio if "{n}" in molde
                                else None),
                      "rota": ROTAS[MOLDES.index(escolhido)]})
    return lista
