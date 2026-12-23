# Exercício 52: As letras de um texto
#
# Cada letra tem uma posição, a partir do 0. As negativas contam do fim: -1 é
# a última, -2 é a penúltima.
#
#   t  e  x  t  o
#   0  1  2  3  4

import teste

palavra = "python"

primeira = palavra[0]
ultima = palavra[-1]

teste.igual(primeira, "p")
teste.igual(ultima, "n")
