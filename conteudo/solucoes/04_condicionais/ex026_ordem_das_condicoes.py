# Exercício 26: A ordem importa
#
# O Python testa as condições de cima para baixo e fica com a primeira que for
# verdadeira. As outras nem são olhadas.

import teste


def conceito(nota):
    if nota >= 9:
        return "ótimo"
    elif nota >= 7:
        return "bom"
    elif nota >= 5:
        return "regular"
    return "ruim"


teste.igual(conceito(10), "ótimo")
teste.igual(conceito(7), "bom")
teste.igual(conceito(5), "regular")
teste.igual(conceito(2), "ruim")
