# Exercício 43: Valor padrão
#
# Um parâmetro pode ter um valor padrão, usado quando ninguém passa outro. Os
# que têm padrão vêm sempre depois dos que não têm.

import teste


def saudar(nome, saudacao="Olá"):
    return f"{saudacao}, {nome}!"


teste.igual(saudar("Bia"), "Olá, Bia!")
teste.igual(saudar("Bia", "Oi"), "Oi, Bia!")
