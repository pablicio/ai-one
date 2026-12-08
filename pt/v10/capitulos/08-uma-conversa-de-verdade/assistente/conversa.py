"""Uma conversa com um torcedor: histórico no banco, resumo
quando passa do limite, resposta em fluxo e novas
tentativas."""
import os
import random
import time

import httpx
import psycopg
from openai import APIConnectionError, APITimeoutError, OpenAI

from assistente.llm import SEM_PENSAR, URL

PADRAO = "postgresql://assistente:assistente@db/clube"
BANCO = os.environ.get("DATABASE_URL", PADRAO)
CRIA = """
CREATE TABLE IF NOT EXISTS mensagens (
    ordem serial PRIMARY KEY, telefone text, papel text,
    texto text, quando timestamptz DEFAULT now());
CREATE TABLE IF NOT EXISTS resumos (
    telefone text, ate int, texto text)"""


def tokens(texto):
    """Quantos tokens o servidor conta neste texto."""
    r = httpx.post(URL.removesuffix("/v1") + "/tokenize",
                   json={"content": texto})
    return len(r.json()["tokens"])


def com_tentativas(chamada, vezes=4):
    """Chama de novo se a rede ou o servidor falharem,
    esperando 1, 2, 4... segundos, com um pouco de sorteio."""
    for i in range(vezes):
        try:
            return chamada()
        except (APIConnectionError, APITimeoutError):
            if i == vezes - 1:
                raise
            time.sleep(2**i * random.uniform(0.8, 1.2))


class Conversa:
    def __init__(self, telefone, sistema, limite=1500,
                 manter=4):
        self.telefone, self.sistema = telefone, sistema
        self.limite, self.manter = limite, manter
        self.llm = OpenAI(base_url=URL, api_key="local",
                          timeout=60, max_retries=0)
        self.db = psycopg.connect(BANCO, autocommit=True)
        self.db.execute(CRIA)
        self.resumo, self.mensagens = self.carrega()

    def carrega(self):
        """O último resumo e as mensagens depois dele."""
        r = self.db.execute(
            "SELECT ate, texto FROM resumos WHERE"
            " telefone = %s ORDER BY ate DESC LIMIT 1",
            (self.telefone,))
        ate, resumo = r.fetchone() or (0, None)
        r = self.db.execute(
            "SELECT ordem, papel, texto FROM mensagens WHERE"
            " telefone = %s AND ordem > %s ORDER BY ordem",
            (self.telefone, ate))
        return resumo, r.fetchall()

    def esquece(self):
        """Apaga a conversa deste telefone."""
        for tabela in ("mensagens", "resumos"):
            self.db.execute(f"DELETE FROM {tabela} WHERE "
                            "telefone = %s", (self.telefone,))
        self.resumo, self.mensagens = None, []

    def guarda(self, papel, texto):
        ordem = self.db.execute(
            "INSERT INTO mensagens (telefone, papel, texto)"
            " VALUES (%s, %s, %s) RETURNING ordem",
            (self.telefone, papel, texto)).fetchone()[0]
        self.mensagens.append((ordem, papel, texto))

    def contexto(self):
        sistema = self.sistema
        if self.resumo:
            sistema += "\n\nResumo da conversa: " + self.resumo
        return [{"role": "system", "content": sistema}] + [
            {"role": p, "content": t}
            for _, p, t in self.mensagens]

    def tamanho(self):
        return sum(tokens(m["content"])
                   for m in self.contexto())

    def responde(self, texto, ao_chegar=lambda p: None):
        """Responde em fluxo; devolve o texto e os segundos
        até o primeiro pedaço."""
        self.guarda("user", texto)
        inicio = time.time()

        def chamada():
            partes, primeiro = [], None
            fluxo = self.llm.chat.completions.create(
                model="local", messages=self.contexto(),
                temperature=0, max_tokens=200, stream=True,
                extra_body=SEM_PENSAR)
            for evento in fluxo:
                pedaco = evento.choices[0].delta.content or ""
                if pedaco and primeiro is None:
                    primeiro = time.time() - inicio
                partes.append(pedaco)
                ao_chegar(pedaco)
            return "".join(partes), primeiro

        resposta, primeiro = com_tentativas(chamada)
        self.guarda("assistant", resposta)
        if self.tamanho() > self.limite:
            self.resume()
        return resposta, primeiro

    def resume(self):
        """Troca as mensagens antigas por um resumo."""
        velhas = self.mensagens[:-self.manter]
        self.mensagens = self.mensagens[-self.manter:]
        texto = "\n".join(f"{p}: {t}" for _, p, t in velhas)
        if self.resumo:
            texto = f"Resumo anterior: {self.resumo}\n" + texto
        pedido = ("Resuma esta conversa de atendimento em "
                  "até quatro frases. Guarde nomes, números, "
                  "datas e o que o torcedor quer.\n\n" + texto)

        def chamada():
            return self.llm.chat.completions.create(
                model="local", temperature=0, max_tokens=200,
                messages=[{"role": "user", "content": pedido}],
                extra_body=SEM_PENSAR)

        r = com_tentativas(chamada)
        self.resumo = r.choices[0].message.content
        self.db.execute(
            "INSERT INTO resumos VALUES (%s, %s, %s)",
            (self.telefone, velhas[-1][0], self.resumo))
