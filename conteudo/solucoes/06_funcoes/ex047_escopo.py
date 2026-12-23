# Exercício 47: Dentro e fora da função
#
# As variáveis criadas em uma função só existem dentro dela. Se a função muda
# um nome, ele passa a ser só dela, mesmo que haja outro igual do lado de
# fora.
#
# O jeito limpo é receber o valor, devolver o novo e deixar quem chamou
# guardá-lo.

import teste

pontos = 10


def marcar(pontos):
    return pontos + 5


pontos = marcar(pontos)

teste.igual(pontos, 15)
