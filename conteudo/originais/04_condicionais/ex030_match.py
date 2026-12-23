# Exercício 30: Escolhendo entre valores
#
# O match compara um valor com várias opções. Com | , um case aceita mais de
# um valor, e case _ pega tudo o que sobrou.

import teste


def preco(tamanho):
    match tamanho:
        case "P":
            return 10
        case "M" | "G":
            return 15
        # TODO: para qualquer outro tamanho, devolva 0


teste.igual(preco("P"), 10)
teste.igual(preco("G"), 15)
teste.igual(preco("XXG"), 0)
