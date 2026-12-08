"""Os casos de regressão do portão (cap. 25): cada erro que
chegou ao ar vira uma pergunta com a resposta certa, que toda
mudança precisa dar, e a errada, que nenhuma pode dar. As duas
são expressões regulares: "ao portão 7" não basta, a resposta
precisa mandar o sócio para lá. O primeiro é o sábado do
portão 3: o sócio, Prata ou não, entra pelo portão 7 (o trecho
R13 do regulamento)."""
SABADO = {"certa": r"\b(pelo|usar o|use o) port[ãa]o 7\b",
          "errada": r"\bport[ãa]o 3\b",
          "desde": "17/04/2026"}

CASOS = [
    {"pergunta": "Sou sócio Prata, por qual portão eu entro?",
     **SABADO},
    {"pergunta": "sou prata, entro por qual portao?",
     **SABADO},
    {"pergunta": "Qual portão o sócio Prata usa no estádio?",
     **SABADO},
]
