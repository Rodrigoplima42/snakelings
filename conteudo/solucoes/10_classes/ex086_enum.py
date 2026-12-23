# Exercício 86: Uma lista de opções
#
# Para um conjunto fixo de opções, use um Enum. Cada opção tem um nome e um
# valor, e não é igual ao valor dela:
#
#   Cor.AZUL          a opção
#   Cor.AZUL.value    o valor, "azul"
#
# Compare opção com opção. Assim, um erro de digitação não passa batido.

from enum import Enum

import teste


class Status(Enum):
    ABERTO = "aberto"
    PAGO = "pago"


def pode_enviar(status):
    return status == Status.PAGO


teste.igual(pode_enviar(Status.PAGO), True)
teste.igual(pode_enviar(Status.ABERTO), False)
