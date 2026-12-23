# Exercício 16: O resto da divisão
#
# O % dá o que sobra de uma divisão: 7 % 2 dá 1, porque 7 é 3 vezes 2 e
# sobra 1. Um número é par quando, dividido por 2, não sobra nada.

import teste

numero = 14

par = numero / 2 == 0

teste.igual(par, True)
