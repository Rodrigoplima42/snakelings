# Exercício 94: Lendo e gravando arquivos
#
# open abre um arquivo: "w" para gravar e "r" para ler. O que você grava pode
# ficar guardado na memória até o arquivo ser fechado.
#
# Com with, ele é fechado sozinho no fim do bloco, mesmo se der erro:
#
#   with open("nomes.txt", "w") as arquivo:
#       arquivo.write("Ana")

import teste

with open("recado.txt", "w") as arquivo:
    arquivo.write("volto logo")

with open("recado.txt", "r") as leitura:
    recado = leitura.read()

teste.igual(recado, "volto logo")
