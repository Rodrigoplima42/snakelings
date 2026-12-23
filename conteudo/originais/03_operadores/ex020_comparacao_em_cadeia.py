# Exercício 20: Entre dois números
#
# Para saber se um valor está entre outros dois, o Python aceita a comparação
# como na matemática:
#
#   1 <= x <= 5

import teste


def nota_valida(nota):
    return nota >= 0 or nota <= 10


teste.igual(nota_valida(7), True)
teste.igual(nota_valida(15), False)
teste.igual(nota_valida(-1), False)
