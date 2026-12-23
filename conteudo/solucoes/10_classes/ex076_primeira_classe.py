# Exercício 76: Uma classe
#
# Uma classe é um molde para criar objetos. O __init__ roda quando um objeto é
# criado e guarda os dados nele. O primeiro parâmetro, self, é o próprio
# objeto, e o Python o passa sozinho.

import teste


class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas


livro = Livro("Dom Casmurro", 256)

teste.igual(livro.titulo, "Dom Casmurro")
teste.igual(livro.paginas, 256)
