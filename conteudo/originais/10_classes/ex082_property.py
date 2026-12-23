# Exercício 82: Um método que parece um dado
#
# Com @property acima, um método é usado sem parênteses, como se fosse um
# atributo. O valor é calculado na hora, e nunca fica desatualizado.

import teste


class Pedido:
    def __init__(self, preco, quantidade):
        self.preco = preco
        self.quantidade = quantidade

    # TODO: deixe usar total sem parênteses
    def total(self):
        return self.preco * self.quantidade


pedido = Pedido(5, 3)
pedido.quantidade = 4

teste.igual(pedido.total, 20)
