# Exercício 87: Tentando
#
# Quando algo dá errado, o Python lança uma exceção, que derruba o programa.
# Com try, você tenta. Com except, diz o que fazer se der errado:
#
#   try:
#       ...
#   except ValueError:
#       ...

import teste


def ler_idade(texto):
    return int(texto)


teste.igual(ler_idade("30"), 30)
teste.igual(ler_idade("trinta"), None)
