# Exercício 90: A mensagem do erro
#
# Com as, a exceção fica guardada em uma variável, e str() dá a mensagem
# dela:
#
#   except ValueError as erro:

import teste


def dividir(a, b):
    if b == 0:
        raise ValueError("não dá para dividir por zero")
    return a / b


try:
    dividir(1, 0)
except ValueError as erro:
    mensagem = str(erro)

teste.igual(mensagem, "não dá para dividir por zero")
