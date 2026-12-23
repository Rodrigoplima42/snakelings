# Exercício 19: E, ou, não
#
# Em Python, os operadores lógicos são palavras em inglês:
#
#   a and b  verdadeiro se os dois forem
#   a or b   verdadeiro se pelo menos um for
#   not a    o contrário de a
#
# Para entrar no brinquedo é preciso ter altura e ter ingresso.

import teste

altura = 1.60
tem_ingresso = True

pode_entrar = altura >= 1.40 and tem_ingresso

teste.igual(pode_entrar, True)
