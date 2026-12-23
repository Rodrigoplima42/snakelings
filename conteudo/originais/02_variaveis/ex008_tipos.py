# Exercício 8: Texto não é número
#
# Todo valor tem um tipo. Os mais comuns:
#
#   int    número inteiro         42
#   float  número com decimais    3.14
#   str    texto                  "oi"
#   bool   verdadeiro ou falso    True
#
# "20", entre aspas, é um texto. O Python não faz contas com ele.

import teste

idade = "20"

teste.igual(idade + 1, 21)
