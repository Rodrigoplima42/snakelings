# Exercício 99: Decoradores
#
# O @dataclass e o @property são decoradores. Um decorador é uma função que
# recebe outra e devolve uma versão com algo a mais. O *args repassa todos os
# valores, sejam quantos forem.
#
# Este deveria contar as chamadas e devolver o resultado da função original.

import teste

chamadas = []


def contar(funcao):
    def nova(*args):
        chamadas.append(funcao.__name__)
        return funcao(*args)

    return nova


@contar
def somar(a, b):
    return a + b


teste.igual(somar(2, 3), 5)
teste.igual(somar(1, 1), 2)
teste.igual(chamadas, ["somar", "somar"])
