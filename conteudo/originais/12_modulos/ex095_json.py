# Exercício 95: JSON
#
# JSON é o formato mais usado para trocar dados entre programas. O módulo json
# faz os dois caminhos:
#
#   json.dumps(dados)   de um valor do Python para um texto JSON
#   json.loads(texto)   de um texto JSON para um valor do Python

import json

import teste

texto = '{"nome": "Bia", "idade": 19, "ativa": true}'

pessoa = json.dumps(texto)

teste.igual(pessoa["nome"], "Bia")
teste.igual(pessoa["ativa"], True)
