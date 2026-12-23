# Exercício 53: Um pedaço do texto
#
# texto[a:b] pega o pedaço que começa na posição a e vai até antes da b. Sem o
# primeiro número, começa do início. Sem o segundo, vai até o fim.

import teste

data = "25/12/2026"

dia = data[1:2]
ano = data[7:]

teste.igual(dia, "25")
teste.igual(ano, "2026")
