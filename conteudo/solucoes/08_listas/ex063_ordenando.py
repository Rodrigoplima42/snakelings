# Exercício 63: Ordenando
#
#   lista.sort()   ordena a própria lista e devolve None
#   sorted(lista)  devolve uma lista nova, sem mexer na original
#
# Aqui, a ordem de chegada precisa ser mantida.

import teste

chegada = [30, 10, 20]

em_ordem = sorted(chegada)

teste.igual(em_ordem, [10, 20, 30])
teste.igual(chegada, [30, 10, 20])
