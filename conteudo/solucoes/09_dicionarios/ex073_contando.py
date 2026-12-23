# Exercício 73: Contando com um dicionário
#
# Na primeira vez que uma palavra aparece, ela ainda não está no dicionário, e
# não há o que somar. O get resolve, começando do zero.

import teste


def contar(texto):
    vezes = {}
    for palavra in texto.split():
        vezes[palavra] = vezes.get(palavra, 0) + 1
    return vezes


vezes = contar("o rato roeu o rabo do rato e o rei riu")

teste.igual(vezes["o"], 3)
teste.igual(vezes["rato"], 2)
teste.igual(vezes["rei"], 1)
