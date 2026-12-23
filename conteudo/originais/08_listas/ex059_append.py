# Exercício 59: Acrescentando a uma lista
#
# append acrescenta um item no fim da própria lista. Diferente dos métodos de
# texto, ele não devolve nada: a lista é que muda.

import teste

compras = ["arroz", "feijão"]

compras = compras.append("café")

teste.igual(compras, ["arroz", "feijão", "café"])
