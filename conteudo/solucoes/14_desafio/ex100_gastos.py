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
        if gasto.valor <= 0:
            raise ValueError("valor inválido")
        self.gastos.append(gasto)

    @property
    def total(self):
        return sum(gasto.valor for gasto in self.gastos)

    @property
    def restante(self):
        return self.limite - self.total

    def por_categoria(self):
        """Um dicionário com a soma dos gastos de cada categoria."""
        somas = {}
        for gasto in self.gastos:
            somas[gasto.categoria] = somas.get(gasto.categoria, 0) + gasto.valor
        return somas

    def maiores_que(self, valor):
        """As descrições dos gastos acima do valor, em ordem alfabética."""
        return sorted(g.descricao for g in self.gastos if g.valor > valor)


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
