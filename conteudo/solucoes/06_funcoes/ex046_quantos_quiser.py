# Exercício 46: Quantos valores quiser
#
# Com um * antes do nome, o parâmetro aceita quantos valores vierem, e eles
# chegam juntos em uma tupla. O print é assim.

import teste


def somar(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total


teste.igual(somar(1, 2, 3), 6)
teste.igual(somar(), 0)
