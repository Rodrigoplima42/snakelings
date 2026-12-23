# Exercício 79: Da classe ou do objeto?
#
# O que é criado direto na classe, fora do __init__, é um só para todos os
# objetos. O que é criado com self no __init__ é de cada um.

import teste


class Mochila:
    def __init__(self, dono):
        self.dono = dono
        self.itens = []

    def guardar(self, item):
        self.itens.append(item)


ana = Mochila("Ana")
bia = Mochila("Bia")
ana.guardar("caderno")

teste.igual(ana.itens, ["caderno"])
teste.igual(bia.itens, [])
