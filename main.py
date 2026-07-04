# Cadastro de 10 funcionários

for i in range(3):
    print(f"\nFuncionário {i + 1}")

    # Entrada de dados
    nome = input("Digite o nome: ")
    cargo = input("Digite o cargo: ")

    # Processamento
    if cargo == "Gerente":
        salario = 20000
    elif cargo == "Supervisor":
        salario = 10000
    elif cargo == "Analista":
        salario = 5000
    else:
        salario = 2000

    # Saída
    print("---------------------------")
    print(f"Nome: {nome}")
    print(f"Cargo: {cargo}")
    print(f"Salário: R$ {salario:.2f}")
    print("---------------------------")