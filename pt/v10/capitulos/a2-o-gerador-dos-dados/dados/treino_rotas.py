"""O conjunto de treino do roteador (capítulo 27): mensagens
escritas à mão no jeito da torcida, com gíria de Belém e áudio
transcrito, nenhuma igual às 100 de teste de `mensagens.py`."""
import re

# o jeito da torcida: gíria de Belém e áudio transcrito
GIRIA = re.compile(r"égua|mana|maninho|pai d'égua|bora|eita|"
                   r"kkk|vcs|tô|tá|pq|áudio|né|então", re.I)

FIXO = [
    "égua, que horas começa o jogo de sábado?",
    "o portão do setor C abre que horas?",
    "manda aí o preço do ingresso da arquibancada descoberta",
    "quanto é o plano prata por mês?",
    "sócio ouro senta onde no clássico?",
    "pode entrar com bandeira no Ninho?",
    "criança de colo paga?",
    "o check-in fecha quantas horas antes?",
    "maninho, meia-entrada vale pra professor?",
    "tem estacionamento perto do estádio?",
    "qual o endereço do Ninho mesmo?",
    "então é o seguinte né eu queria saber se o plano garça "
    "real tem direito a camisa",
    "oi bom dia é... eu queria saber quanto que tá o ingresso "
    "do setor A pro jogo da copa do brasil",
    "como funciona o sócio remido?",
    "dependente precisa fazer check-in também?",
    "que dia é o clássico das águas?",
    "pode levar power bank?",
    "tem desconto pra idoso?",
    "o jogo vai passar na tv?",
    "bora saber: caravana precisa de quantas pessoas?",
    "qual o horário do atendimento de vocês?",
    "o setor D é coberto?",
    "pai d'égua o time! aliás, a loja do estádio abre dia de "
    "jogo?",
    "mana, quantos dependentes o plano ouro deixa ter?",
    "ingresso comprado pode trocar de setor?",
    "áudio: ô pessoal boa noite, só queria saber se entra com "
    "comida, a gente vai levar as crianças",
    "precisa imprimir o ingresso ou vale no celular?",
    "quem tem plano prata pode ir no clássico se pagar a "
    "diferença?",
    "o check-in do jogo de quarta já abriu?",
    "aceita cartão na bilheteria?",
    "até que idade é meia?",
    "como faço pra virar sócio pelo site?",
    "o Ninho tem banheiro família?",
    "então... a minha dúvida é sobre a carência, quanto tempo "
    "depois de virar sócio eu posso fazer check-in",
    "tem ônibus especial dia de jogo?",
    "o desconto de sócio vale na série c?",
    "eita, o jogo mudou de horário?",
    "pode levar cadeira de praia?",
    "quanto custa a mensalidade do plano garça real?",
    "sócio pode comprar ingresso pra amigo?",
    "e a taxa da caravana, é por pessoa?",
    "a meia vale no setor A?",
    "o estádio tem elevador?",
    "dependente paga meia?",
    "tem fila preferencial pra gestante?",
    "o plano dá desconto na loja?",
    "qual portão é o da torcida visitante?",
    "posso cancelar o check-in se não for?",
    "quantos ingressos o sócio pode comprar com desconto?",
    "égua, o regulamento novo mudou o quê?",
]
AGENTE = [
    "sou o 104233 e meu check-in sumiu do app",
    "quanto fica 6 ingressos do B1 pra mim que sou sócio, "
    "117820",
    "meu boleto venceu e pagou, mas tá bloqueado, sócio "
    "121004",
    "abre um chamado pra mim, o app não mostra meu plano, "
    "sócio 109977",
    "somos 32 de Marabá, caravana no setor D, quanto dá tudo?",
    "quero mudar meu plano pro garça real, sou o 130551",
    "então moça é o seguinte eu sou sócio 112340 e o meu "
    "filho não aparece como dependente no aplicativo",
    "debitaram duas vezes no cartão, sócio 126601",
    "quero tirar meu dependente, sócio 101288",
    "faz a conta: 3 meias e 2 ingressos comuns no setor C",
    "minha mensalidade tá em dia? sou o 118007",
    "o pix caiu dobrado, 133902",
    "quanto pago em 4 do setor A na série C sendo sócio?",
    "meu check-in diz que não sou sócio, número 107455",
    "quero cancelar o débito automático, 124410",
    "égua, meu plano sumiu do app, sócio 119203",
    "áudio: oi eu sou o sócio cento e quinze mil e doze e o "
    "check-in não deixa eu escolher o setor",
    "calcula pra mim 22 ingressos de caravana no B2",
    "vê se meu pagamento de fevereiro entrou, sócio 102998",
    "quero passar meu plano pro meu irmão, sou o 128734",
    "quanto fica 10 ingressos do setor C na copa do brasil?",
    "meu filho fez 18 ontem, tira ele de dependente, 116420",
    "não recebi o boleto de março, sócio 135011",
    "maninho, consulta aí meu cadastro, 110034",
    "quero voltar pro prata, tá caro, sócio 122567",
    "meu cartão mudou, como atualizo? 105660",
    "check-in feito mas não aparece o QR code, 131208",
    "quanto dá 2 ingressos do A com desconto de sócio?",
    "fui cobrado depois de cancelar, sócio 114790",
    "quero incluir minha esposa no plano, 127345",
    "o app diz mensalidade atrasada mas paguei, 103561",
    "caravana de 40 no C pro estadual, total?",
    "abre chamado: meu nome tá errado no cadastro, 120876",
    "sou sócio 136204, quantos check-ins ainda tenho?",
    "quero trocar o setor do meu check-in, 108912",
]
PESSOA = [
    "que vergonha esse time, devolve meu dinheiro",
    "o segurança do portão 3 foi grosso comigo agora",
    "PARABÉNS PELA VITÓRIA ❤️🤍",
    "tô na catraca e o QR não passa, o jogo já começou",
    "o técnico tem que sair, não dá mais",
    "égua, que golaço do 11!!",
    "a cerveja tava quente no intervalo, lamentável",
    "áudio: alô alô é que eu tô aqui na frente do estádio com "
    "meu pai que é cadeirante e não tão deixando entrar",
    "vocês são uns incompetentes, ninguém responde",
    "meu filho se perdeu no setor B1, socorro",
    "o gramado tá horrível, quem cuida disso?",
    "obrigado pelo atendimento de ontem, a moça foi ótima",
    "esse goleiro é muito ruim kkkkk",
    "a torcida deles tá jogando coisa no nosso setor agora",
    "quero falar com uma pessoa, não com robô",
    "vou processar o clube",
    "o banheiro do setor C tá alagado agora",
    "tô passando mal na arquibancada, onde tem enfermaria?",
    "pai d'égua a festa da torcida hoje!",
    "o juiz roubou a gente, vcs vão fazer alguma coisa?",
    "minha mãe caiu na escada do setor A agora",
    "vocês deviam contratar um centroavante",
    "a fila da bilheteria tá parada há uma hora",
    "é uma vergonha cobrar isso de mensalidade com esse time",
    "o camarote tá sem ar condicionado, absurdo",
    "obrigado Garça, 100 anos de paixão ❤️",
    "roubaram meu celular no portão, quem eu procuro?",
    "o hino tocou errado hoje, que falta de respeito",
    "tô preso no elevador do Ninho",
    "a escalação de hoje foi um erro",
    "os ingressos acabaram e eu tô aqui fora com meu filho",
    "melhor clube do norte!!!",
    "o som do estádio tá alto demais, minha filha tá chorando",
    "parem de mandar mensagem, não quero mais receber",
    "a organização da saída foi um caos, quase teve briga",
]


def treino():
    """Lista de (texto, rota)."""
    return ([(t, "fixo") for t in FIXO]
            + [(t, "agente") for t in AGENTE]
            + [(t, "pessoa") for t in PESSOA])
