# Exercício 77: Guardando no objeto
#
# Só o que é guardado em self continua no objeto. Uma variável comum some
# quando o método acaba.

import teste


class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


caneta = Produto("caneta", 2.5)

teste.igual(caneta.nome, "caneta")
teste.igual(caneta.preco, 2.5)
