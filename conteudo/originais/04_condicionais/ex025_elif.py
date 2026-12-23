# Exercício 25: Senão, se
#
# Para testar outra condição quando a primeira falha, use elif. É a junção de
# else e if em uma palavra só.

import teste


def sinal(numero):
    if numero > 0:
        return "positivo"
    else if numero < 0:
        return "negativo"
    else:
        return "zero"


teste.igual(sinal(5), "positivo")
teste.igual(sinal(-5), "negativo")
teste.igual(sinal(0), "zero")
