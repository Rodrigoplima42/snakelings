# Exercício 61: Removendo durante o laço
#
# Tirar itens de uma lista enquanto o for a percorre bagunça a contagem, e
# alguns são pulados.
#
# Em vez de remover os que não servem, monte uma lista nova com os que servem.

import teste

notas = [3, 4, 8, 2, 1, 9]

boas = []
for nota in notas:
    if nota >= 5:
        boas.append(nota)
notas = boas

teste.igual(notas, [8, 9])
