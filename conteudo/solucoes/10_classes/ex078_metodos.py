# Exercício 78: Métodos
#
# Um método é uma função de dentro da classe. Para usar os dados do objeto,
# ele passa sempre por self.

import teste


class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        return self.largura * self.altura


porta = Retangulo(2, 3)

teste.igual(porta.area(), 6)
