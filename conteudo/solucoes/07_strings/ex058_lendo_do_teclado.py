# Exercício 58: Lendo do teclado
#
# input() espera a pessoa digitar uma linha e a devolve, sempre como texto.
#
# Aqui, o snakelings digita por você.
#
# Entrada do programa:
#   Ana
#   20
#
# Saída esperada:
#   Ana faz 21 no ano que vem

nome = input()
idade = int(input())

print(f"{nome} faz {idade + 1} no ano que vem")
