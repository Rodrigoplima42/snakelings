# Exercício 81: Classes que só guardam dados
#
# Para uma classe que é só um conjunto de dados, o @dataclass escreve o
# __init__ e a comparação por você. Basta listar os campos, com o tipo de
# cada um.
#
# O @ vai em uma linha própria, logo acima da classe.

from dataclasses import dataclass

import teste


# TODO: marque a classe como uma dataclass
class Ponto:
    x: int
    y: int


a = Ponto(3, 4)
b = Ponto(3, 4)

teste.igual(a.x, 3)
teste.igual(a == b, True)
