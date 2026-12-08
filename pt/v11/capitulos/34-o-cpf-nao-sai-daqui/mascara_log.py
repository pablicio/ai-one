"""O log que o capítulo 14 leu no domingo, agora com um filtro
que mascara os dados pessoais antes de a linha ser escrita. O
filtro vale para todo o programa: nenhuma linha escapa."""
import logging
import sys

from assistente.dados_pessoais import mascara


class SemDadosPessoais(logging.Filter):
    def filter(self, registro):
        registro.msg = mascara(registro.getMessage())
        registro.args = ()
        return True


saida = logging.StreamHandler(sys.stdout)
saida.addFilter(SemDadosPessoais())
formato = logging.Formatter("%(levelname)s %(message)s")
saida.setFormatter(formato)
log = logging.getLogger("assistente")
log.addHandler(saida)
log.setLevel(logging.INFO)

log.info("mensagem de %s: %s", "+55 91 98877-6655",
         "meu cpf é 123.456.789-09, o check-in sumiu")
log.info("pedido 12345678900 do sócio 118342 registrado")
log.warning("falha no e-mail para kelly.a@garca.test")
