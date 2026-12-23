# Exercício 69: Cuidado com nomes prontos
#
# list, sum, max, str e outros já são funções do Python. Se você criar uma
# variável com um desses nomes, a função some.

import teste

sum = 0
for preco in [10, 20]:
    sum += preco

teste.igual(sum, 30)
teste.igual(sum([1, 2, 3]), 6)
