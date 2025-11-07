from operacao import realizar_operacao
from interface import obter_numeros, imprimir_resultado


def main():
    print("*" * 35)
    print("Bem-vindo à calculadora!")
    print("*" * 35)

    num1, opcao, num2 = obter_numeros()
    resultado = realizar_operacao(num1, opcao, num2)
    imprimir_resultado(num1, opcao, num2, resultado)


if __name__ == "__main__":
    main()
