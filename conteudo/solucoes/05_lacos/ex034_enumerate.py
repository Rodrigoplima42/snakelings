# Exercício 34: Com a posição junto
#
# Quando você precisa do item e da posição, enumerate entrega os dois. Ele
# conta a partir do 0, a menos que você diga outro começo:
#
#   for i, item in enumerate(lista, start=10):
#
# Saída esperada:
#   1. lavar
#   2. secar
#   3. guardar

tarefas = ["lavar", "secar", "guardar"]

for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")
