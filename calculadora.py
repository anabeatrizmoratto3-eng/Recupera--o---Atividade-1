def obter_numeros():
    try:
        num1 = float(input("Digite um número: "))
        opcao = input("Digite uma operação matemática (+, -, *, /): ").strip()
        num2 = float(input("Digite outro número: "))
        return num1, opcao, num2
    except ValueError:
        print("Erro: digite apenas números válidos.")
        return obter_numeros()
