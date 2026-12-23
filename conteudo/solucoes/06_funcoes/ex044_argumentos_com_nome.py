# Exercício 44: Passando pelo nome
#
# Na chamada, dá para dizer o nome de cada parâmetro. Aí a ordem deixa de
# importar, e fica claro o que é o quê:
#
#   dividir(total=10, partes=2)
#
# Não mexa na função: corrija a chamada.

import teste


def aplicar_desconto(preco, porcentagem):
    return preco - preco * porcentagem / 100


# Um produto de 200 reais, com 10% de desconto.
final = aplicar_desconto(preco=200, porcentagem=10)

teste.igual(final, 180)
