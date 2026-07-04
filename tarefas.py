# ==========================================
# AGENDADOR DE TAREFAS
# Autor: Paulo Oliveira
# ==========================================
import os
import time

# Array (Lista) que armazenará todas as tarefas
tarefas = []

def mensagem_sucesso(texto):

    print(f"\n✅ {texto}")

    time.sleep(2)

    limpar_tela()

# -------------------------
# Limpar Tela
# -------------------------
def limpar_tela():

    # Windows
    if os.name == "nt":
        os.system("cls")

    # Linux e macOS
    else:
        os.system("clear")

# -------------------------
# Cadastro de tarefa
# -------------------------
def cadastrar_tarefa():

    print("\n===== CADASTRAR TAREFA =====")

    descricao = input("Descrição: ")
    data = input("Data (dd/mm/aaaa): ")
    hora_inicio = input("Hora de início: ")
    hora_termino = input("Hora de término: ")

    tarefa = {
        "descricao": descricao,
        "data": data,
        "inicio": hora_inicio,
        "termino": hora_termino
    }

    tarefas.append(tarefa)

    mensagem_sucesso("Tarefa cadastrada com sucesso!")




# -------------------------
# Listar tarefas
# -------------------------
def listar_tarefas():

    print("\n===== LISTA DE TAREFAS =====")

    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return

    for i in range(len(tarefas)):

        print(f"\nTarefa {i + 1}")
        print(f"Descrição : {tarefas[i]['descricao']}")
        print(f"Data       : {tarefas[i]['data']}")
        print(f"Início     : {tarefas[i]['inicio']}")
        print(f"Término    : {tarefas[i]['termino']}")


# -------------------------
# Remover tarefa
# -------------------------
def remover_tarefa():

    listar_tarefas()

    if len(tarefas) == 0:
        return

    numero = int(input("\nDigite o número da tarefa para remover: "))

    if numero >= 1 and numero <= len(tarefas):
        tarefas.pop(numero - 1)
        mensagem_sucesso("Tarefa removida com sucesso!")
    else:
        mensagem_sucesso("Tarefa removida com sucesso!")


# -------------------------
# Pesquisar tarefa
# -------------------------
def pesquisar_tarefa():

    palavra = input("\nDigite uma palavra da descrição: ")

    encontrou = False

    print("\n===== RESULTADO =====")

    for tarefa in tarefas:

        if palavra.lower() in tarefa["descricao"].lower():

            print("----------------------------")
            print("Descrição :", tarefa["descricao"])
            print("Data      :", tarefa["data"])
            print("Início    :", tarefa["inicio"])
            print("Término   :", tarefa["termino"])

            encontrou = True

    if encontrou == False:
        print("Nenhuma tarefa encontrada.")


# -------------------------
# Menu
# -------------------------
def menu():

    while True:

        print("\n==============================")
        print("      AGENDADOR DE TAREFAS")
        print("==============================")
        print("1 - Cadastrar tarefa")
        print("2 - Listar tarefas")
        print("3 - Pesquisar tarefa")
        print("4 - Remover tarefa")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_tarefa()

        elif opcao == "2":
            listar_tarefas()

        elif opcao == "3":
            pesquisar_tarefa()

        elif opcao == "4":
            remover_tarefa()

        elif opcao == "5":
            print("\nPrograma encerrado!")
            break

        else:
            print("\nOpção inválida!")


# Programa principal
menu()