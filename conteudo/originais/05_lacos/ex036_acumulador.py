# Exercício 36: Acumulando um resultado
#
# Um laço costuma ir juntando o resultado em uma variável criada antes dele. O
# valor inicial dela importa: deve ser um que não atrapalhe a conta.
#
# O fatorial de 5 é 1 x 2 x 3 x 4 x 5.

import teste


def fatorial(n):
    resultado = 0
    for numero in range(1, n + 1):
        resultado *= numero
    return resultado


teste.igual(fatorial(5), 120)
teste.igual(fatorial(1), 1)
