# Exercício 49: Uma função que chama a si mesma
#
# Isso é recursão. Ela precisa de um caso em que não se chama mais, senão
# nunca acaba.
#
# A soma até 4 é 4 + a soma até 3, que é 3 + a soma até 2...

import teste


def soma_ate(n):
    # TODO: quando n for 0, devolva 0
    return n + soma_ate(n - 1)


teste.igual(soma_ate(4), 10)
teste.igual(soma_ate(100), 5050)
