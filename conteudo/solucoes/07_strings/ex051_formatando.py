# Exercício 51: Formatando números
#
# Dentro das chaves, dois pontos dizem como mostrar o valor:
#
#   {x:.2f}   duas casas decimais       3.50
#   {x:04}    zeros na frente até 4     0042
#   {x:,.2f}  separa os milhares        1,234.50
#
# O Python usa o padrão dos Estados Unidos, com o ponto nos decimais.

import teste

preco = 1234.5
codigo = 42

etiqueta = f"R$ {preco:.2f}"
barras = f"nº {codigo:04}"

teste.igual(etiqueta, "R$ 1234.50")
teste.igual(barras, "nº 0042")
