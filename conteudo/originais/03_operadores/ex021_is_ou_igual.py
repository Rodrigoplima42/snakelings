# Exercício 21: Igual ou o mesmo?
#
#   a == b   os dois têm o mesmo valor?
#   a is b   são o mesmo objeto na memória?
#
# Para comparar valores, use sempre == . O is serve para o None:
#
#   if vencedor is None:
#
# O snakelings reprova o is com um texto ou número escrito no código. Sozinho,
# o Python só dá um aviso.
#
# Entrada do programa:
#   azul

import teste

resposta = input()

acertou = resposta is "azul"

teste.igual(acertou, True)
