# Exercício 69: Cuidado com nomes prontos
#
# list, sum, max, str e outros já são funções do Python. Se você criar uma
# variável com um desses nomes, a função some.

import teste

total = 0
for preco in [10, 20]:
    total += preco

teste.igual(total, 30)
teste.igual(sum([1, 2, 3]), 6)
