# Exercício 38: Um laço dentro do outro
#
# Para cada volta do laço de fora, o de dentro dá todas as voltas dele. O
# end="" faz o print não pular linha.
#
# Desenhe uma escada: a linha 1 tem um asterisco, a 2 tem dois...
#
# Saída esperada:
#   *
#   **
#   ***
#   ****

for linha in range(1, 5):
    for coluna in range(linha):
        print("*", end="")
    print()
