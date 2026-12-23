# Exercício 62: A mesma lista com dois nomes
#
# O = não copia uma lista: ele só dá outro nome para ela. Mudar por um nome
# muda pelo outro.
#
# Para ter uma cópia de verdade, use lista.copy()

import teste

original = [1, 2, 3]

copia = original.copy()
copia[0] = 99

teste.igual(copia, [99, 2, 3])
teste.igual(original, [1, 2, 3])
