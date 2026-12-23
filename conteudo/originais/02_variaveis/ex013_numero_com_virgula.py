# Exercício 13: Ponto, e não vírgula
#
# Em Python, a parte decimal vem depois de um ponto. A vírgula tem outro
# trabalho: ela separa valores, e 1,75 vira um par com o 1 e o 75.

import teste

altura = 1,75

teste.igual(altura, 1.75)
