# Exercício 12: Quase iguais
#
# Os números com decimais são guardados de forma aproximada: 0.1 + 0.2 dá
# 0.30000000000000004. Por isso, não os compare com == . Use math.isclose,
# que aceita uma diferença minúscula:
#
#   math.isclose(a, b)

import math

import teste

soma = 0.1 + 0.2
print("A raiz de 2 é", math.sqrt(2))

deu_certo = math.isclose(soma, 0.3)

teste.igual(deu_certo, True)
