# Exercício 65: Uma lista a partir de outra
#
# Criar uma lista a partir de outra é tão comum que cabe em uma linha:
#
#   [o que guardar for item in lista]
#
#   [n + 1 for n in [1, 2]]   dá [2, 3]

import teste

precos = [10, 20, 30]

dobrados = [preco * 2 for preco in precos]

teste.igual(dobrados, [20, 40, 60])
