# Exercício 64: Uma tabela
#
# Uma lista de listas é uma tabela: tabela[linha][coluna].
#
# [linha] * 2 não cria duas linhas: repete a mesma lista duas vezes, e mudar
# uma muda a outra. Cada linha precisa ser criada de novo.

import teste

tabela = [[0, 0, 0]] * 2
tabela[0][1] = 5

teste.igual(tabela, [[0, 5, 0], [0, 0, 0]])
