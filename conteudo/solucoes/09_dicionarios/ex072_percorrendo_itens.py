# Exercício 72: Chaves e valores no laço
#
# Um for em um dicionário entrega só as chaves. Para ter a chave e o valor,
# percorra dicionario.items()
#
# Saída esperada:
#   Ana tem 25
#   Bia tem 19

idades = {"Ana": 25, "Bia": 19}

for nome, idade in idades.items():
    print(nome, "tem", idade)
