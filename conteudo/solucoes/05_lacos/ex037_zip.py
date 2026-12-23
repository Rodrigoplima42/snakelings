# Exercício 37: Duas listas ao mesmo tempo
#
# zip junta duas listas, item com item, e o for recebe um par a cada volta:
#
#   for a, b in zip(lista1, lista2):
#
# Saída esperada:
#   Ana: 9
#   Bia: 7
#   Caio: 10

nomes = ["Ana", "Bia", "Caio"]
notas = [9, 7, 10]

for nome, nota in zip(nomes, notas):
    print(f"{nome}: {nota}")
