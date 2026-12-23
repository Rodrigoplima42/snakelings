# Exercício 91: Uma exceção sua
#
# Para criar um tipo de exceção, basta uma classe que herda de Exception. O
# pass é para um bloco que não precisa de nada dentro.

import teste


class SaldoInsuficiente(Exception):
    pass


def pagar(saldo, preco):
    if preco > saldo:
        raise SaldoInsuficiente("faltam " + str(preco - saldo))
    return saldo - preco


try:
    pagar(10, 50)
    mensagem = ""
except SaldoInsuficiente as erro:
    mensagem = str(erro)

teste.igual(mensagem, "faltam 40")
