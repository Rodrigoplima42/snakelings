# Exercício 17: Potência
#
# Elevar a uma potência é com ** . O ^ existe, mas faz outra coisa, com os
# bits do número, e o resultado engana.

import teste

lado = 5

area = lado ** 2

teste.igual(area, 25)
