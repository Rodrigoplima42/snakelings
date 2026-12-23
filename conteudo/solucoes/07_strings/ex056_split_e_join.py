# Exercício 56: Separando e juntando
#
#   "a b c".split()           separa em uma lista: ["a", "b", "c"]
#   "-".join(["a", "b"])      junta em um texto: "a-b"
#
# O join é um método do separador, e não da lista. Parece ao contrário, mas é
# assim mesmo.

import teste

frase = "bom dia flor do dia"
palavras = frase.split()

junto = "_".join(palavras)

teste.igual(palavras, ["bom", "dia", "flor", "do", "dia"])
teste.igual(junto, "bom_dia_flor_do_dia")
