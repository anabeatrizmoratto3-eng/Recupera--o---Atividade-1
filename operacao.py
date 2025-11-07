def realizar_operacao(num1, opcao, num2):
    if opcao == "+":
        return num1 + num2
    elif opcao == "-":
        return num1 - num2
    elif opcao == "*":
        return num1 * num2
    elif opcao == "/":
        if num2 == 0:
            return "Erro: não é possível dividir por zero!"
        return num1 / num2
    else:
        return "Erro: operação inválida!"
