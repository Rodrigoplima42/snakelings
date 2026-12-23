# Exercício 67: O padrão que não se renova
#
# O valor padrão de um parâmetro é criado uma vez só, junto com a função. Se
# for uma lista, todas as chamadas usam a mesma, e os itens vão se juntando.
#
# O costume é usar None como padrão e criar a lista dentro da função.

import teste


def anotar(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista


teste.igual(anotar("pão"), ["pão"])
teste.igual(anotar("leite"), ["leite"])
teste.igual(anotar("ovo", ["sal"]), ["sal", "ovo"])
