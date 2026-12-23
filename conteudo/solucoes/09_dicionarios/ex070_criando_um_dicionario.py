# Exercício 70: De uma chave a um valor
#
# Um dicionário liga chaves a valores:
#
#   idades = {"Ana": 25, "Bia": 19}
#   idades["Ana"]         dá 25
#   idades.get("Zé", 0)   dá 0, porque não há Zé
#
# Com colchetes, pedir uma chave que não existe derruba o programa. O get
# devolve o que você disser.

import teste

estoque = {"caneta": 12, "lápis": 30}

teste.igual(estoque["lápis"], 30)
teste.igual(estoque.get("borracha", 0), 0)
