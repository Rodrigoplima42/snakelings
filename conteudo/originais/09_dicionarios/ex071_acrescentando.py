# Exercício 71: Acrescentando ao dicionário
#
# Dicionário não tem append. Para acrescentar ou mudar, atribua à chave:
#
#   idades["Caio"] = 28
#
# E del idades["Caio"] remove.

import teste

capitais = {"Bahia": "Salvador"}

capitais.append("Ceará", "Fortaleza")

teste.igual(capitais["Ceará"], "Fortaleza")
teste.igual(len(capitais), 2)
