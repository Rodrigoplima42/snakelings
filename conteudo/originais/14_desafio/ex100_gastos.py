# Exercício 100: Desafio final: gastos do mês
#
# Último exercício! Ele junta classes, listas, dicionários e exceções.
# Complete os cinco TODOs. O teste para no primeiro erro, então siga a ordem
# deles.

from dataclasses import dataclass

import teste


@dataclass
class Gasto:
    descricao: str
    categoria: str
    valor: float


class Orcamento:
    def __init__(self, limite):
        self.limite = limite
        self.gastos = []

    def registrar(self, gasto):
        # TODO 1: se o valor não for maior que zero, lance um ValueError
        self.gastos.append(gasto)

    @property
    def total(self):
        # TODO 2: a soma do valor de todos os gastos
        return 0

    @property
    def restante(self):
        # TODO 3: quanto ainda dá para gastar antes de chegar ao limite
        return 0

    def por_categoria(self):
        """Um dicionário com a soma dos gastos de cada categoria."""
        somas = {}
        # TODO 4: some cada gasto na categoria dele
        return somas

    def maiores_que(self, valor):
        """As descrições dos gastos acima do valor, em ordem alfabética."""
        # TODO 5: use uma compreensão com if e sorted
        return []


mes = Orcamento(500)
mes.registrar(Gasto("padaria", "comida", 39.5))
mes.registrar(Gasto("ônibus", "transporte", 80))
mes.registrar(Gasto("mercado", "comida", 210.5))

try:
    mes.registrar(Gasto("engano", "comida", -10))
    recusou = False
except ValueError:
    recusou = True

teste.igual(recusou, True)
teste.igual(mes.total, 330)
teste.igual(mes.restante, 170)
teste.igual(mes.por_categoria(), {"comida": 250, "transporte": 80})
teste.igual(mes.maiores_que(50), ["mercado", "ônibus"])
