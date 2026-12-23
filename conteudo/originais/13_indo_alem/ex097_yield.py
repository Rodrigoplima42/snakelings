# Exercício 97: Um valor por vez
#
# Uma função com yield é um gerador: ela entrega um valor, para e, quando
# pedem outro, continua de onde estava. O return, ao contrário, acaba com ela.

import teste


def contagem_regressiva(n):
    while n > 0:
        return n
        n -= 1


teste.igual(list(contagem_regressiva(3)), [3, 2, 1])
