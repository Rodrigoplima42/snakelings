# Exercício 89: Lançando uma exceção
#
# Se uma função recebe algo que não aceita, ela pode avisar lançando uma
# exceção:
#
#   raise ValueError("a mensagem")

import teste


def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("saldo insuficiente")
    return saldo - valor


teste.igual(sacar(100, 30), 70)

try:
    sacar(100, 500)
    avisou = False
except ValueError:
    avisou = True
teste.igual(avisou, True)
