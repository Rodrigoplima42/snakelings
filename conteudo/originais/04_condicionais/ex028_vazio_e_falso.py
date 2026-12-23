# Exercício 28: Vazio vale como falso
#
# Em uma condição, o Python aceita qualquer valor. O que é vazio ou zero vale
# como falso, e o resto, como verdadeiro:
#
#   falsos: 0, "", [], None
#
# Por isso, para saber se um texto não está vazio, basta escrever if texto:

import teste


def saudar(nome):
    if nome == True:
        return "Olá, " + nome
    return "Olá, visitante"


teste.igual(saudar("Bia"), "Olá, Bia")
teste.igual(saudar(""), "Olá, visitante")
