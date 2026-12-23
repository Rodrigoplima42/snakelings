# Exercício 11: Convertendo tipos
#
# Para converter um valor, use o nome do tipo:
#
#   int("30")   dá o número 30
#   str(30)     dá o texto "30"
#   float("2.5")
#
# Sem converter, o * repete o texto: "30" * 2 dá "3030".

import teste

preco = "30"

total = int(preco) * 2

teste.igual(total, 60)
