# Exercício 18: Atalhos de conta
#
# Para mudar uma variável a partir do valor que ela já tem, há um atalho:
#
#   x += 5   é o mesmo que  x = x + 5
#
# Existe também com -, * e /. O Python não tem o ++ de outras linguagens.

import teste

visitas = 9
visitas += 1

teste.igual(visitas, 10)
