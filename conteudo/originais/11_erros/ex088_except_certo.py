# Exercício 88: O except certo
#
# Cada except segura um tipo de exceção. Se for outro, ela passa direto e
# derruba o programa. O nome certo está na mensagem do erro.
#
#   IndexError         posição que não existe na lista
#   KeyError           chave que não existe no dicionário
#   ZeroDivisionError  divisão por zero

import teste


def preco_de(produto):
    precos = {"pão": 1, "leite": 5}
    try:
        return precos[produto]
    except IndexError:
        return 0


teste.igual(preco_de("leite"), 5)
teste.igual(preco_de("carro"), 0)
