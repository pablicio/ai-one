"""Detectar e mascarar dados pessoais num texto: CPF (com os
dígitos verificadores), telefone e e-mail. O ingênuo, só por
formato, fica ao lado, para comparar."""
import re

INGENUO = re.compile(r"\d{3}\.?\d{3}\.?\d{3}-?\d{2}")
CPF = re.compile(r"(?<![\d.])(\d{3})[.\s]?(\d{3})[.\s]?"
                 r"(\d{3})[-.\s]?(\d{2})(?![\d-])")
TELEFONE = re.compile(r"(?:\+55\s?)?\(?\d{2}\)?\s?"
                      r"9\d{4}-?\d{4}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def cpf_valido(digitos):
    """Os dois dígitos verificadores do CPF: cada um é uma
    soma ponderada dos anteriores, resto 11."""
    if len(set(digitos)) == 1:          # 000.000.000-00
        return False
    for n in (9, 10):
        soma = sum(int(d) * (n + 1 - i)
                   for i, d in enumerate(digitos[:n]))
        if (soma * 10) % 11 % 10 != int(digitos[n]):
            return False
    return True


def acha(texto):
    """Os trechos com dado pessoal: (tipo, início, fim)."""
    achados = [("cpf", m.start(), m.end())
               for m in CPF.finditer(texto)
               if cpf_valido("".join(m.groups()))]
    achados += [("telefone", m.start(), m.end())
                for m in TELEFONE.finditer(texto)]
    achados += [("email", m.start(), m.end())
                for m in EMAIL.finditer(texto)]
    sem_sobrepor, fim = [], -1
    for a in sorted(achados, key=lambda a: a[1]):
        if a[1] >= fim:                 # o primeiro vence
            sem_sobrepor.append(a)
            fim = a[2]
    return sem_sobrepor


def mascara(texto):
    """O texto com cada dado pessoal trocado pelo tipo."""
    for tipo, inicio, fim in reversed(acha(texto)):
        texto = texto[:inicio] + f"[{tipo}]" + texto[fim:]
    return texto
