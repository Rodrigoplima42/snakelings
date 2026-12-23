# Exercício 80: Como um objeto aparece
#
# Se a classe tem o método __str__, o print o usa para mostrar o objeto. Sem
# ele, aparece algo como <__main__.Horario object at 0x7f...>.
#
# São dois _ de cada lado. Os métodos com nomes assim são chamados pelo
# próprio Python.
#
# Saída esperada:
#   A aula começa às 19h30

class Horario:
    def __init__(self, hora, minuto):
        self.hora = hora
        self.minuto = minuto

    def __str__(self):
        return f"{self.hora}h{self.minuto:02}"


inicio = Horario(19, 30)
print("A aula começa às", inicio)
