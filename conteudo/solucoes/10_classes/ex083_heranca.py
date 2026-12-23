# Exercício 83: Herança
#
# Uma classe pode partir de outra e ganhar tudo o que ela tem. O nome da outra
# vai entre parênteses:
#
#   class Gato(Animal):

import teste


class Animal:
    def __init__(self, nome):
        self.nome = nome

    def apresentar(self):
        return "Eu sou " + self.nome


class Cachorro(Animal):
    def latir(self):
        return "Au!"


rex = Cachorro("Rex")

teste.igual(rex.apresentar(), "Eu sou Rex")
teste.igual(rex.latir(), "Au!")
