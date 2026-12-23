# Exercício 55: O que um texto sabe fazer
#
# Os métodos de um texto não o alteram: devolvem um novo. Se você não guardar
# o resultado, ele se perde.
#
#   texto.strip()  tira os espaços das pontas
#   texto.upper()  passa para maiúsculas

import teste

cupom = "  natal10 "

cupom = cupom.strip()
cupom = cupom.upper()

teste.igual(cupom, "NATAL10")
