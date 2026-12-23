# Exercício 35: Parando e pulando
#
#   break     sai do laço
#   continue  pula para a próxima volta
#
# Some só os números positivos e pare ao encontrar um zero.

import teste

soma = 0
for numero in [5, -3, 8, 0, 100]:
    if numero == 0:
        break
    if numero < 0:
        continue
    soma += numero

teste.igual(soma, 13)
