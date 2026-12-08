"""Uma ELIZA de torcedor: regras de padrão e resposta, como a
de Weizenbaum em 1966, sem nenhum conhecimento do clube."""
import re

TROCA = {"eu": "você", "meu": "seu", "minha": "sua",
         "me": "te", "estou": "está", "sou": "é",
         "comigo": "com você"}
REGRAS = [
    (r"(.*)\bclássico\b(.*)",
     ["O clássico mexe muito com você?",
      "Fale mais sobre esse clássico."]),
    (r"\b(?:eu )?(?:quero|preciso) (.*)",
     ["Por que você precisa {0}?",
      "O que mudaria se você {0}?"]),
    (r"\bmeu (pai|avô|neto|filho)\b(.*)",
     ["Conte mais sobre o seu {0}.",
      "O seu {0} também torce?"]),
    (r"\b(?:sou|estou) (.*)",
     ["Há quanto tempo você é {0}?", "Como é ser {0}?"]),
    (r"(.*)\?", ["Por que você pergunta isso?",
                 "O que você acha?"]),
]
GENERICAS = ["Entendo.", "Continue.",
             "E como isso faz você se sentir?"]
vezes = {}


def reflete(trecho):
    """Troca a pessoa: o 'meu' do torcedor vira o 'seu'."""
    palavras = trecho.lower().strip(" .!?").split()
    return " ".join(TROCA.get(p, p) for p in palavras)


def responde(frase):
    for i, (padrao, respostas) in enumerate(REGRAS):
        achou = re.search(padrao, frase.lower())
        if achou:
            n = vezes[i] = vezes.get(i, -1) + 1
            molde = respostas[n % len(respostas)]
            return molde.format(*map(reflete, achou.groups()))
    n = vezes["?"] = vezes.get("?", -1) + 1
    return GENERICAS[n % len(GENERICAS)]


if __name__ == "__main__":
    for frase in ["Sou sócio da Garça desde 1971.",
                  "Meu neto quer ir ao clássico comigo.",
                  "Preciso saber se ele entra pela minha "
                  "carteirinha.",
                  "Ele entra ou não entra?",
                  "Você não sabe nada do regulamento.",
                  "Meu pai me levava ao estádio."]:
        print(f"> {frase}\n  {responde(frase)}")
