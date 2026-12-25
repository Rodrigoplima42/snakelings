"""Roda os exercícios em outro processo, para que nada neles derrube o snakelings."""

import json
import os
import select
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from enum import Enum, auto
from pathlib import Path

LIMITE_SEGUNDOS = 5
LIMITE_SAIDA = 50_000  # bytes

# Memória em KB e tempo de processador em segundos. O segundo só serve para o caso de o snakelings
# ser morto e deixar para trás um exercício que não termina.
COM_LIMITES = 'ulimit -v 1500000; ulimit -t 20; exec "$0" "$@"'


class Situacao(Enum):
    PASSOU = auto()
    NAO_ENTENDEU = auto()  # erro de sintaxe: nem começou a rodar
    CAIU = auto()  # uma exceção derrubou o programa
    FALHOU = auto()  # uma verificação do teste.py não bateu
    SAIDA_DIFERENTE = auto()
    NAO_TERMINA = auto()  # estourou o tempo ou imprimiu sem parar


@dataclass
class Erro:
    """Um problema em um ponto do exercício. A linha é 0 quando não é de nenhuma específica."""

    mensagem: str
    linha: int = 0
    coluna: int = 0
    trecho: str = ""


@dataclass
class Resultado:
    situacao: Situacao
    saida: str = ""
    esperada: str = ""
    erro: Erro | None = None

    @property
    def passou(self):
        return self.situacao is Situacao.PASSOU


def avaliar(exercicio, fonte):
    """A fonte é o arquivo do aluno, o original ou a solução do exercício."""
    with tempfile.TemporaryDirectory(prefix="snakelings-") as pasta:
        anotacao = Path(pasta, "erro.json")
        saida, codigo = _rodar(anotacao, exercicio, fonte, pasta)
        if codigo is None:
            return Resultado(Situacao.NAO_TERMINA, saida)
        saida = _normalizar(saida)
        if anotacao.exists():
            erro = json.loads(anotacao.read_text(encoding="utf-8"))
            situacao = Situacao.CAIU if erro.pop("rodou") else Situacao.NAO_ENTENDEU
            return Resultado(situacao, saida, erro=_localizar(fonte, **erro))

    if codigo != 0:
        return Resultado(Situacao.FALHOU, saida)
    esperada = exercicio.saida_esperada
    if esperada is not None and _normalizar(esperada) != saida:
        return Resultado(Situacao.SAIDA_DIFERENTE, saida, _normalizar(esperada))
    return Resultado(Situacao.PASSOU, saida)


def _rodar(anotacao, exercicio, fonte, pasta):
    """Devolve a saída e o código com que terminou, ou None no lugar dele se precisou ser encerrado."""
    vigia = Path(__file__).with_name("vigia.py")
    comando = [sys.executable, "-X", "utf8", "-W", "error::SyntaxWarning"]
    comando += [vigia, anotacao, exercicio.raiz, fonte]
    # Sem o sorteio do hash, um conjunto aparece sempre na mesma ordem.
    ambiente = {**os.environ, "PYTHONHASHSEED": "0", "PYTHON_COLORS": "0"}
    processo = subprocess.Popen(
        ["sh", "-c", COM_LIMITES, *comando],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        cwd=pasta,
        env=ambiente,
    )
    with processo:
        try:
            processo.stdin.write(exercicio.entrada.encode())
            processo.stdin.close()
        except BrokenPipeError:
            pass  # terminou sem ler o que tinha para ler, e tudo bem

        saida = b""
        prazo = time.monotonic() + LIMITE_SEGUNDOS
        try:
            while len(saida) <= LIMITE_SAIDA:
                pronto, _, _ = select.select([processo.stdout], [], [], max(0, prazo - time.monotonic()))
                pedaco = os.read(processo.stdout.fileno(), 65536) if pronto else None
                if pedaco == b"":
                    return saida.decode(errors="replace"), processo.wait(max(0.1, prazo - time.monotonic()))
                if pedaco is None:
                    break
                saida += pedaco
        except subprocess.TimeoutExpired:
            pass
        finally:
            processo.kill()  # não faz nada se já terminou
    return saida.decode(errors="replace"), None


def _localizar(fonte, mensagem, linha, coluna):
    linhas = fonte.read_text(encoding="utf-8", errors="replace").splitlines()
    if not 1 <= linha <= len(linhas):
        return Erro(mensagem)
    return Erro(mensagem, linha, coluna, linhas[linha - 1])


def _normalizar(texto):
    """Ignora espaços no fim das linhas e linhas em branco no fim do texto."""
    return "\n".join(linha.rstrip() for linha in texto.split("\n")).rstrip()
