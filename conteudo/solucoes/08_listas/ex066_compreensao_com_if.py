# Exercício 66: Escolhendo os itens
#
# Um if no fim escolhe quais itens entram:
#
#   [item for item in lista if condição]

import teste

numeros = [1, 2, 3, 4, 5, 6]

pares = [n for n in numeros if n % 2 == 0]

teste.igual(pares, [2, 4, 6])
