# Exercício 68: Tuplas
#
# Uma tupla é como uma lista, mas entre parênteses, e não muda depois de
# criada. Serve para valores que andam juntos, como um ponto no mapa.
#
# Para "mudar" uma, crie outra.

import teste

ponto = (3, 4)

# Anda uma casa para a direita.
ponto = (ponto[0] + 1, ponto[1])

teste.igual(ponto, (4, 4))
