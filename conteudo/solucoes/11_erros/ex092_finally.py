# Exercício 92: Aconteça o que acontecer
#
# O bloco finally roda sempre, com ou sem erro, e até depois de um return. É
# onde se arruma a casa.

import teste

passos = []


def cozinhar(ingrediente):
    passos.append("acende o fogo")
    try:
        if ingrediente == "pedra":
            raise ValueError("isso não se come")
        return "pronto"
    except ValueError:
        return "deu errado"
    finally:
        passos.append("apaga o fogo")


teste.igual(cozinhar("ovo"), "pronto")
teste.igual(cozinhar("pedra"), "deu errado")
teste.igual(passos, ["acende o fogo", "apaga o fogo"] * 2)
