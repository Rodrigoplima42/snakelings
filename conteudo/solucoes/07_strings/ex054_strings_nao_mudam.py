# Exercício 54: Textos não mudam
#
# Depois de criado, um texto não pode ser alterado por dentro. O que se faz é
# criar outro. replace devolve um texto novo com a troca feita:
#
#   texto.replace("velho", "novo")

import teste

palavra = "gato"

palavra = palavra.replace("g", "p")

teste.igual(palavra, "pato")
