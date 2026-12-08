"""O tráfego da temporada: as mensagens que chegam ao clube
de 1º de março a 2 de maio de 2026, com o que a Kelly fez
com o rascunho de cada uma. Inventadas, com semente fixa."""
import datetime as dt
import random

from dados.mensagens import INICIOS, MOLDES, ROTAS

INICIO, FIM = dt.date(2026, 3, 1), dt.date(2026, 5, 2)
# os domingos de jogo grande e as terças em que a venda abre
CLASSICOS = [dt.date(2026, 3, 7), dt.date(2026, 3, 28),
             dt.date(2026, 4, 25), dt.date(2026, 5, 2)]
VENDAS = {dt.date(2026, 3, 16): 2300,   # o 2º clássico
          dt.date(2026, 4, 27): 3100}   # a final
# assuntos que a temporada trouxe e o volume 10 não tinha
NOVOS = [
    ("sorteio", dt.date(2026, 3, 15),
     ["como participo do sorteio dos ingressos da final?",
      "sou sócio {n}, to concorrendo no sorteio?",
      "quando sai o resultado do sorteio??",
      "o sorteio vale pra sócio prata?"]),
    ("reforcos", dt.date(2026, 4, 5),
     ["o zagueiro novo já pode jogar domingo?",
      "é verdade que o clube contratou o centroavante do "
      "Pirarucu?",
      "quando apresentam os reforços?"]),
]
# a chance de a Kelly aprovar o rascunho sem mexer
APROVA = {"estadio": 0.95, "check-in": 0.55, "ingresso": 0.5,
          "plano": 0.5, "pagamento": 0.45, "dependente": 0.35,
          "atleta": 0.85, "outro": 0.6, "sorteio": 0.05,
          "reforcos": 0.9}
CANAIS = ["whatsapp"] * 78 + ["app"] * 14 + ["site"] * 8
# o peso de cada hora do dia (0 a 23), numa semana comum
HORAS = [1, 1, 0, 0, 0, 1, 3, 6, 10, 10, 9, 8, 9, 8, 7, 7, 7,
         8, 9, 11, 12, 10, 6, 3]


def telefone(socio):
    """O celular de um sócio: o mesmo para o mesmo id, e dois
    sócios nunca com o mesmo (a conta embaralha sem
    repetir)."""
    return f"+55 91 9{(socio * 48271 + 13) % 10**8:08d}"


def volume(dia):
    """Quantas mensagens chegam no dia."""
    if dia == INICIO:
        return 412                      # o dia do lançamento
    base = 290 * [1.3, 1.1, 1.0, 1.0, 1.1, 0.9, 0.8][
        dia.weekday()]
    for jogo in CLASSICOS:
        falta = (jogo - dia).days
        if 0 <= falta <= 6:        # a semana do clássico
            base *= [4.0, 6.0, 5.0, 4.5, 4.0, 3.5, 3.0][falta]
    return round(base) + VENDAS.get(dia, 0)


def assunto_novo(rng, dia):
    """Às vezes, a mensagem é de um assunto da temporada."""
    for assunto, desde, frases in NOVOS:
        dias = (dia - desde).days
        chance = min(0.25, 0.02 * dias)
        if dias >= 0 and rng.random() < chance:
            return assunto, rng.choice(frases)
    return None


def rascunho(rng, assunto, rota):
    """O que a Kelly fez: aprovado, corrigido, descartado
    ou pessoa (sem rascunho), os minutos e se o erro era
    grave."""
    if rota == "pessoa":
        return "pessoa", round(rng.uniform(2, 6), 1), False
    if rng.random() < APROVA[assunto]:
        minutos = round(rng.uniform(0.2, 1.0), 1)
        return "aprovado", minutos, False
    if rng.random() < 0.8:
        grave = rng.random() < 0.25  # regra ou preço
        return "corrigido", round(rng.uniform(2, 6), 1), grave
    return "descartado", round(rng.uniform(3, 8), 1), False


def mensagens_do_dia(rng, dia, contador):
    lista = []
    venda = VENDAS.get(dia, 0)
    for i in range(volume(dia)):
        if i < venda:                   # a hora da venda: 10h
            hora, minuto = 10, rng.randrange(60)
        elif dia == INICIO:             # no ar às 8h
            hora = rng.choices(range(8, 24), HORAS[8:])[0]
            minuto = rng.randrange(60)
        else:
            hora = rng.choices(range(24), HORAS)[0]
            minuto = rng.randrange(60)
        quando = dt.datetime.combine(dia, dt.time(
            hora, minuto, rng.randrange(60)))
        socio = rng.randint(100000, 137999)
        novo = assunto_novo(rng, dia)
        if novo:
            assunto, molde = novo
            rota = "fixo"
        else:
            k = rng.randrange(len(MOLDES))
            assunto, _, _, molde = MOLDES[k]
            rota = ROTAS[k]
        texto = rng.choice(INICIOS) + molde.format(n=socio)
        if rng.random() < 0.3:
            texto = texto.lower().replace("?", "")
        do_socio = rng.random() < 0.55  # do celular dele
        situacao, minutos, grave = rascunho(rng, assunto,
                                            rota)
        lista.append({
            "quando": quando, "canal": rng.choice(CANAIS),
            "telefone": (telefone(socio) if do_socio
                         else "+55 91 9" + str(
                             rng.randrange(10**8)).zfill(8)),
            "socio": socio if do_socio else None,
            "texto": texto, "molde": molde,
            "assunto": assunto, "rota": rota,
            "rascunho": situacao, "minutos": minutos,
            "grave": grave})
    lista.sort(key=lambda m: m["quando"])
    for m in lista:
        contador[0] += 1
        m["id"] = f"m{contador[0]:06d}"
    return lista


def temporada(semente=2026):
    """As mensagens da temporada, em ordem de chegada."""
    rng = random.Random(semente)
    contador, todas = [0], []
    dia = INICIO
    while dia <= FIM:
        todas += mensagens_do_dia(rng, dia, contador)
        dia += dt.timedelta(days=1)
    return todas


def do_dia(dia, semente=2026):
    return [m for m in temporada(semente)
            if m["quando"].date() == dia]
