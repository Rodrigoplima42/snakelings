# Exercício 15: Duas divisões
#
#   17 / 5   dá 3.4  (divisão exata)
#   17 // 5  dá 3    (só a parte inteira)
#
# Quantas caixas cheias dá para montar com 17 ovos, a 5 por caixa?

import teste

ovos = 17

caixas = ovos // 5

teste.igual(caixas, 3)
