def obter_numeros():
    while True:
        try:
            num1 = float(input("Digite um número: "))
            opcao = input("Digite uma operação matemática (+, -, *, /): ").strip()
            num2 = float(input("Digite outro número: "))
            return num1, opcao, num2
        except ValueError:
            print("Por favor, digite apenas números válidos.")


def imprimir_resultado(num1, opcao, num2, resultado):
    operacoes = {
        "+": "soma",
        "-": "subtração",
        "*": "multiplicação",
        "/": "divisão"
    }

    if opcao in operacoes:
        print(f"O resultado da {operacoes[opcao]} entre {num1} e {num2} é {resultado}")
    else:
        print(f"Operação inválida: {opcao}")
