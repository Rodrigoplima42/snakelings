# Exercício 98: Um gerador só roda uma vez
#
# Com parênteses em vez de colchetes, uma compreensão vira um gerador. Ele não
# ocupa memória com a lista toda, mas, depois de percorrido, acabou: não
# sobra nada para a segunda vez.
#
# Se você vai usar os valores mais de uma vez, guarde-os em uma lista.

import teste

precos = [10, 20, 30]

com_taxa = (preco + 5 for preco in precos)

teste.igual(sum(com_taxa), 75)
teste.igual(max(com_taxa, default=0), 35)
