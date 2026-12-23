# Exercício 74: Conjuntos: sem repetição
#
# Um conjunto (set) guarda valores sem repetir e sem ordem. Ele se escreve com
# chaves, {1, 2}, mas {} vazio é um dicionário. O conjunto vazio é set().

import teste


def quantos_diferentes(itens):
    vistos = set()
    for item in itens:
        vistos.add(item)
    return len(vistos)


teste.igual(quantos_diferentes(["sol", "lua", "sol"]), 2)
