"""A verificação usada pelos exercícios."""

import ast
import math
import os
import sys


def igual(obtido, esperado):
    """Confere se o valor obtido é o esperado. O primeiro que não for encerra o programa."""
    descricao = _primeiro_argumento(sys._getframe(1))
    if _sao_iguais(obtido, esperado):
        print("✓", descricao)
        return
    print("✗", descricao)
    print("    esperado:", repr(esperado))
    print("    obtido:  ", repr(obtido))
    # Sai na hora, e não com uma exceção, para que nenhum except do exercício a segure.
    sys.stdout.flush()
    os._exit(1)


def _sao_iguais(a, b):
    if isinstance(a, bool) != isinstance(b, bool):
        return False  # para o Python, True == 1
    if isinstance(a, float) and isinstance(b, (int, float)):
        return math.isclose(a, b, abs_tol=1e-9)
    return a == b


def _primeiro_argumento(quadro):
    """O argumento como está escrito no exercício: igual(dobro(4), 8) se descreve como "dobro(4)"."""
    linha, ultima, inicio, fim = list(quadro.f_code.co_positions())[quadro.f_lasti // 2]
    try:
        with open(quadro.f_code.co_filename, "rb") as arquivo:
            linhas = arquivo.read().splitlines()[linha - 1 : ultima]
        # As colunas são contadas em bytes. O corte do fim vem antes, para valer em uma linha só.
        linhas[-1] = linhas[-1][:fim]
        linhas[0] = linhas[0][inicio:]
        chamada = b"\n".join(linhas).decode()
        return ast.get_source_segment(chamada, ast.parse(chamada).body[0].value.args[0])
    except (OSError, SyntaxError, IndexError, AttributeError):
        return f"linha {linha}"
