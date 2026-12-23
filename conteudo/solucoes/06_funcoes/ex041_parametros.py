# Exercício 41: Parâmetros
#
# Parâmetros são os valores que a função recebe, com um nome para cada um.
# Quem chama precisa passar todos.

import teste


def area(largura, altura):
    return largura * altura


sala = area(4, 5)

teste.igual(sala, 20)
