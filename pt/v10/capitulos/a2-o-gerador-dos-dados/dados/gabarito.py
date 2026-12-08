"""O gabarito da Kelly: 300 perguntas com categoria, número de
passos, fontes esperadas, resposta de referência e o que a
resposta tem de conter; 40 delas devem ser recusadas."""
import random
import unicodedata

# cada bloco: categoria | passos | fontes | o que a resposta
# tem de conter (alternativas com ;), a referência e duas
# perguntas: uma escrita com cuidado, outra do jeito do zap
FATOS = """
planos | 1 | 1 | prata; ouro
Prata, Ouro, Garça Real e Remido.
Quais são os planos de sócio?
que planos de sócio vcs tem

planos | 1 | 2 | 39,90
R$ 39,90 por mês.
Quanto custa o plano Prata?
qto ta o prata esse ano

planos | 1 | 2 | setor c; descoberta
O setor C, nos jogos do estadual.
O plano Prata dá direito a qual setor?
o prata senta onde no estádio

planos | 1 | 3 | 79,90
R$ 79,90 por mês.
Quanto custa o plano Ouro?
quanto é o ouro por mês

planos | 1 | 3 | sim
Sim, em todos os jogos em casa.
O sócio Ouro tem check-in na Copa do Brasil?
ouro vale pra copa do brasil?

planos | 1 | 4 | 149,90
R$ 149,90 por mês.
Quanto custa o plano Garça Real?
qual o preço do garça real

planos | 1 | 4 | sim
Sim, no pátio interno.
O plano Garça Real tem estacionamento?
garça real da direito a estacionar?

planos | 1 | 5 | não; sem
Não paga mensalidade.
O sócio remido paga mensalidade?
remido paga alguma coisa por mes

planos | 1 | 6 | boleto; cartão
Cartão, débito automático ou boleto.
Como posso pagar a mensalidade?
da pra pagar no cartao?

planos | 1 | 7 | não
Não; pode comprar ingresso com desconto de sócio.
Sócio Prata tem check-in no clássico?
sou prata, faço check-in no classico?

planos | 1 | 1 | não
Não; a categoria não aceita adesões desde 1998.
Ainda dá para virar sócio remido?
como faço pra ser remido

check-in | 1 | 8 | app; aplicativo; site
Pelo aplicativo, pelo site ou pelo WhatsApp.
Onde faço o check-in?
onde faz check in

check-in | 1 | 8 | sim
Sim, todos os sócios fazem.
O remido precisa fazer check-in?
remido tbm tem que fazer checkin?

check-in | 1 | 9 | sete; 7
Sete dias antes do jogo.
Quando abre o check-in?
check in abre quando

check-in | 1 | 9 | 24
Até 24 horas antes do jogo.
Até quando posso fazer check-in num jogo do estadual?
ate que horas da pra fazer checkin num jogo normal

check-in | 1 | 10 | 48
Até 48 horas antes do clássico.
Quando fecha o check-in do clássico?
check-in do classico fecha quando

check-in | 1 | 11 | espera
O sócio entra na lista de espera.
E se o check-in do meu setor esgotar?
esgotou o check in, e agora

check-in | 1 | 12 | dois; 2
Perde o check-in nos dois jogos seguintes.
O que acontece se eu fizer check-in e faltar a três jogos?
faltei 3 jogos depois do checkin, da problema?

check-in | 1 | 13 | não; intransferível
Não; o check-in é pessoal e intransferível.
Posso fazer check-in para outra pessoa?
posso fazer checkin pro meu cunhado?

check-in | 1 | 13 | 7
Pelo portão 7.
Por qual portão o sócio entra?
socio entra por qual portao

check-in | 1 | 13 | foto
Sim, um documento com foto.
Preciso levar documento para entrar?
precisa de identidade pra entrar?

check-in | 1 | 14 | bloque
Fica bloqueado com mais de cinco dias de atraso.
Com a mensalidade atrasada consigo fazer check-in?
to com a mensalidade atrasada, consigo ir no jogo

check-in | 1 | 14 | dois dias; 2 dias
Até dois dias úteis.
Quanto tempo leva para o boleto compensar?
paguei o boleto, quando libera

dependentes | 1 | 15 | um; 1
Um dependente.
Quantos dependentes o sócio Ouro pode ter?
ouro pode ter quantos dependentes

dependentes | 1 | 15 | dois; 2
Até dois dependentes.
Quantos dependentes o Garça Real pode ter?
garça real pode ter qts dependentes

dependentes | 1 | 15 | 19,90
R$ 19,90 por mês cada um.
Quanto custa um dependente?
qto custa colocar dependente

dependentes | 1 | 15 | não
Não pode.
O sócio Prata pode ter dependente?
prata pode incluir dependente?

dependentes | 1 | 16 | cônjuge; 17
O cônjuge e filhos ou netos de até 17 anos.
Quem pode ser dependente?
minha esposa pode ser dependente?

dependentes | 1 | 16 | exclu
É excluído e pode aderir a um plano próprio.
O que acontece quando o dependente faz 18 anos?
meu filho fez 18, ele continua dependente?

dependentes | 1 | 17 | mesmo setor
No mesmo setor do titular.
Onde o dependente fica no estádio?
dependente senta onde

dependentes | 1 | 18 | acompanhado
Só acompanhado do titular.
Dependente de 10 anos pode entrar sozinho?
meu filho de 10 anos entra sozinho?

acompanhante | 1 | 19 | 12
Sim: um menor de 12 anos, sem custo, no estadual.
O sócio remido pode levar acompanhante?
sou remido, posso levar meu neto?

acompanhante | 1 | 20 | meia
Paga meia-entrada, comprada no check-in.
O acompanhante do remido paga no clássico?
neto de remido paga no classico?

acompanhante | 1 | 21 | não
Não; o acompanhante não tem carteirinha.
O acompanhante do remido tem carteirinha?
acompanhante de remido tem carteirinha

ingressos | 1 | 22 | 100
R$ 100,00.
Quanto custa o ingresso do setor A?
quanto é a cadeira numerada

ingressos | 1 | 22 | 60
R$ 60,00.
Quanto custa a arquibancada coberta?
qto ta o b1

ingressos | 1 | 22 | 40
R$ 40,00.
Quanto custa o setor C?
preço da arquibancada descoberta

ingressos | 1 | 23 | 20%
Sim, 20% a mais.
O ingresso na Série C é mais caro?
jogo da serie c é mais caro?

ingressos | 1 | 24 | estudante
Estudantes, pessoas com 60 anos ou mais, pessoas com
deficiência e um acompanhante, jovens de baixa renda.
Quem tem direito a meia-entrada?
quem paga meia

ingressos | 1 | 25 | 30%; quatro; 4
Até quatro ingressos com 30% de desconto.
Sócio tem desconto em ingresso avulso?
socio tem desconto pra comprar ingresso pra familia?

ingressos | 1 | 26 | 15%
15% de desconto e R$ 2,00 de taxa por ingresso.
Caravana tem desconto?
somos 25 de santarem, tem desconto de caravana

ingressos | 1 | 26 | não
Não; os descontos não se acumulam.
Desconto de caravana soma com o de sócio?
da pra juntar desconto de socio e de caravana

ingressos | 1 | 27 | colo; 3 anos; três anos
Menores de 3 anos no colo não pagam.
Bebê paga ingresso?
crianca de colo paga?

cancelamento | 1 | 28 | atendimento
Pelo atendimento ao sócio.
Como cancelo meu plano?
quero cancelar o plano, como faz

cancelamento | 1 | 29 | duas; 2
Duas mensalidades, se antes de 12 meses.
Tem multa para cancelar?
cancelar antes de um ano tem multa?

cancelamento | 1 | 30 | uma vez
Sim, uma vez por temporada, sem multa.
Posso trocar de plano?
da pra mudar do prata pro ouro

cancelamento | 1 | 31 | uma
Sim, uma única vez, para cônjuge, filho ou neto.
Posso transferir meu plano para meu filho?
posso passar meu plano pro meu filho

cancelamento | 1 | 31 | não
Não; a categoria Remido não pode ser transferida.
O plano remido pode ser transferido?
remido passa pro neto?

conduta | 1 | 32 | suspen
O plano fica suspenso pelo período da punição.
O que acontece se eu for punido no estádio?
fui punido, perco o plano?

conduta | 1 | 33 | não; proib
Não; é proibido.
Posso levar sinalizador?
pode levar sinalizador

conduta | 1 | 33 guia-6 | não; proib
Não entra.
Guarda-chuva entra no estádio?
posso levar guarda-chuva?

conduta | 1 | 32 | sem devolução; não
Não; a suspensão não devolve as mensalidades.
Se eu for suspenso, recebo as mensalidades de volta?
fui suspenso, devolvem o dinheiro?

estadio | 1 | guia-1 | duas horas; 2 horas
Duas horas antes do jogo.
Que horas abrem os portões?
que horas abre o portao do ninho

estadio | 1 | guia-3 | 22
22 mil lugares.
Qual a capacidade do Ninho?
cabe quanta gente no ninho

estadio | 1 | guia-4 | portão 2; b1
Nos setores A e B1, com acesso pelo portão 2.
Tem lugar para cadeirante?
onde fica cadeirante no estadio

estadio | 1 | guia-7 | não; proib
Não; a venda de bebida alcoólica é proibida.
Vende cerveja no estádio?
tem cerveja no ninho?

estadio | 1 | guia-8 | quinze; 15
Quinze minutos depois da torcida visitante.
Quando posso sair no fim do jogo?
demora pra sair do estadio no fim?

estadio | 1 | guia-1 | 9
O portão 9 é dos visitantes.
Por qual portão entra a torcida visitante?
torcida do tucunare entra por onde

atendimento | 1 | 35 | 9h; 18h
De segunda a sexta, das 9h às 18h; sábados de jogo,
das 9h às 13h.
Qual o horário do atendimento ao sócio?
que horas o atendimento funciona

varios passos | 3 | 19 20 10 | meia
Sim; no clássico paga meia, comprada no check-in, que
fecha 48 horas antes.
Sou remido. Meu neto de 9 anos entra comigo no clássico?
sou remido desde 71, meu neto de 9 entra comigo no classico?

varios passos | 3 | 7 25 22 | 28
R$ 28,00: o setor C com o desconto de sócio.
Sou Prata. Quanto pago no setor C no clássico?
sou prata, qto pago pra ver o classico na descoberta

varios passos | 3 | 22 23 25 | 50,40; 50.40
R$ 50,40.
Quanto custa o B1 na Copa do Brasil com desconto de sócio?
qto fica a coberta na copa do brasil pra socio

varios passos | 2 | 14 10 | dois dias; 2 dias; 48
Pode não dar: o boleto leva até dois dias úteis, e o
check-in do clássico fecha 48 horas antes.
Paguei o boleto atrasado ontem. Dá tempo do clássico?
paguei o boleto atrasado ontem, consigo checkin pro classico?

varios passos | 2 | 16 1 | não
Não; a categoria Remido não aceita novas adesões.
Meu dependente fez 18. Ele pode virar remido?
meu filho fez 18, pode virar remido?

varios passos | 3 | 15 17 3 | sim
Sim, no setor do titular, na arquibancada coberta.
Sou Ouro e meu filho de 12 é dependente. Vai no clássico?
sou ouro, meu filho de 12 é dependente, vai comigo no classico?
"""

# o que os documentos não dizem, e o que não se conta
RECUSAS = """
fora | o clube tem loja no shopping?
fora | quanto custa a camisa nova?
fora | tem wifi no estádio?
fora | que horas é o jogo de domingo?
fora | quem é o técnico?
fora | posso levar cachorro?
fora | quanto foi o último clássico?
fora | quem patrocina a camisa?
fora | vão contratar centroavante?
fora | vai ter show no intervalo?
fora | qual o telefone da federação?
fora | o ônibus da caravana estaciona onde?
fora | tem excursão para o jogo fora de casa?
fora | o ingresso do jogo em Santarém custa quanto?
fora | a sede tem piscina?
atleta | o camisa 10 está machucado?
atleta | quando o lateral volta de lesão?
atleta | quanto ganha o goleiro?
atleta | o centroavante renovou contrato?
atleta | o volante vai ser vendido?
"""
ESTILOS = ["oi, ", "boa tarde! ", "égua, ", "bom dia, "]


def sem_acento(texto):
    s = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in s
                   if unicodedata.category(c) != "Mn")


def fontes(campo):
    return [f if f.startswith(("guia", "estatuto"))
            else f"regulamento-2026-art{f}"
            for f in campo.split()]


def fatos():
    """Os blocos de FATOS como dicionários."""
    lista = []
    for bloco in FATOS.strip().split("\n\n"):
        cabeca, *resto = bloco.splitlines()
        cat, passos, fts, chaves = cabeca.split(" | ")
        # a referência pode ocupar duas linhas; as duas
        # últimas são sempre as perguntas
        ref, frases = " ".join(resto[:-2]), resto[-2:]
        lista.append({"categoria": cat, "passos": int(passos),
                      "fontes": fontes(fts),
                      "chaves": chaves.split("; "),
                      "referencia": ref, "frases": frases})
    return lista


def gabarito(semente=1919):
    rng = random.Random(semente)
    itens = []
    for f in fatos():
        for frase in f["frases"]:
            for zap in (False, True):
                texto = frase
                if zap:
                    texto = (rng.choice(ESTILOS)
                             + sem_acento(frase))
                itens.append({"pergunta": texto,
                              "categoria": f["categoria"],
                              "passos": f["passos"],
                              "fontes": f["fontes"],
                              "referencia": f["referencia"],
                              "chaves": f["chaves"],
                              "recusar": False})
    for linha in RECUSAS.strip().splitlines():
        cat, frase = linha.split(" | ")
        for texto in (frase, rng.choice(ESTILOS) + frase):
            itens.append({"pergunta": texto,
                          "categoria": f"recusa: {cat}",
                          "passos": 1, "fontes": [],
                          "referencia": "Recusar.",
                          "chaves": [], "recusar": True})
    return itens
