# Exercício 84: Chamando a classe de cima
#
# Se a classe de baixo tem o próprio __init__, o da classe de cima não roda
# sozinho. Chame-o com super():
#
#   super().__init__(...)

import teste


class Conta:
    def __init__(self, dono):
        self.dono = dono
        self.saldo = 0


class ContaEspecial(Conta):
    def __init__(self, dono, limite):
        # TODO: chame o __init__ de Conta
        self.limite = limite


conta = ContaEspecial("Bia", 500)

teste.igual(conta.limite, 500)
teste.igual(conta.dono, "Bia")
teste.igual(conta.saldo, 0)
