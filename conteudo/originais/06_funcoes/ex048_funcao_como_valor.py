# Exercício 48: Função também é valor
#
# Uma função pode ser guardada em uma variável ou passada para outra função.
# Para passar a função em si, escreva só o nome. Com parênteses, você a
# estaria chamando.

import teste


def triplo(numero):
    return numero * 3


def aplicar(numeros, funcao):
    novos = []
    for numero in numeros:
        novos.append(funcao(numero))
    return novos


resultado = aplicar([1, 2, 3], triplo())

teste.igual(resultado, [3, 6, 9])
