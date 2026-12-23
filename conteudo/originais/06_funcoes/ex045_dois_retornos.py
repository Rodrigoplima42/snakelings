# Exercício 45: Devolvendo dois valores
#
# Um return pode ter vários valores, separados por vírgula. Eles saem juntos,
# em uma tupla, e quem chama pode receber cada um em uma variável:
#
#   a, b = funcao()

import teste


def extremos(numeros):
    return min(numeros), max(numeros)


menor = extremos([4, 9, 1])
maior = extremos([4, 9, 1])

teste.igual(menor, 1)
teste.igual(maior, 9)
