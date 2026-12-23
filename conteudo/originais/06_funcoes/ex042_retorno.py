# Exercício 42: Mostrar não é devolver
#
# O print mostra um valor na tela, mas não o entrega a quem chamou. Para isso
# existe o return. Uma função sem return devolve None.

import teste


def dobro(numero):
    print(numero * 2)


teste.igual(dobro(4), 8)
teste.igual(dobro(-3), -6)
