# Exercício 40: Chamando a função
#
# Os parênteses é que chamam a função. Sem eles, você está falando da função
# em si, e nada roda.

import teste


def numero_da_sorte():
    return 7


sorte = numero_da_sorte()

teste.igual(sorte, 7)
