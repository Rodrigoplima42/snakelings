# Exercício 29: Um valor ou outro
#
# Uma armadilha clássica: dia == "sábado" or "domingo" não pergunta duas vezes
# pelo dia. A segunda parte é só o texto "domingo", que não é vazio e vale
# sempre como verdadeiro.
#
# Para comparar com vários valores, use in:
#
#   if x in ("a", "b"):

import teste


def folga(dia):
    if dia in ("sábado", "domingo"):
        return True
    return False


teste.igual(folga("domingo"), True)
teste.igual(folga("terça"), False)
