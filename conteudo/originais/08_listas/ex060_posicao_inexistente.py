# Exercício 60: Uma posição que não existe
#
# As posições começam em 0, então em uma lista de 3 itens a última é a 2.
# Pedir uma que não existe derruba o programa.

import teste

podio = ["Lia", "Rui", "Zeca"]

terceiro = podio[3]

teste.igual(terceiro, "Zeca")
teste.igual(len(podio), 3)
