# Exercício 75: Juntando e cruzando conjuntos
#
#   a | b   o que está em pelo menos um
#   a & b   o que está nos dois
#   a - b   o que está em a e não está em b

import teste

ana = {"praia", "cinema", "trilha"}
bia = {"cinema", "trilha", "museu"}

em_comum = ana + bia

teste.igual(em_comum, {"cinema", "trilha"})
