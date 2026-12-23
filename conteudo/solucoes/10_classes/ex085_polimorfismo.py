# Exercício 85: Cada um do seu jeito
#
# Se vários objetos têm um método com o mesmo nome, dá para chamá-lo sem saber
# de que classe é cada um. A classe de baixo pode trocar um método da de cima:
# basta escrever outro com o mesmo nome.

import teste


class Animal:
    def falar(self):
        return "..."


class Cachorro(Animal):
    def falar(self):
        return "Au!"


class Gato(Animal):
    def falar(self):
        return "Miau!"


sons = [bicho.falar() for bicho in [Cachorro(), Gato()]]

teste.igual(sons, ["Au!", "Miau!"])
