# Exercício 96: Ordenando do seu jeito
#
# sorted aceita uma função em key, que diz por qual valor ordenar. Para uma
# função tão pequena, use lambda, que a cria na hora e sem nome:
#
#   sorted(palavras, key=lambda p: len(p))   do menor para o maior

import teste

alunos = [("Ana", 7), ("Bia", 10), ("Caio", 5)]

# Da menor nota para a maior.
por_nota = sorted(alunos, key=lambda aluno: aluno[1])

teste.igual(por_nota, [("Caio", 5), ("Ana", 7), ("Bia", 10)])
