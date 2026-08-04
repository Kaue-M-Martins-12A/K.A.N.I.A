menu = ("""===== CALCULADORA =====

1 - Somar
2 - Subtrair
3 - Multiplicar
4 - Dividir
5 - Histórico de operações
0 - Sair
""")

import os

os.system("cls")


def somar(entrada):
    soma = 0
    for numero in entrada:
        soma += numero
    return soma


def subtrair(entrada):
    subtracao = entrada[0]
    for numero in entrada[1:]:
        subtracao -= numero
    return subtracao


def multiplicar(entrada):
    produto = entrada[0]
    for numero in entrada[1:]:
        produto *= numero
    return produto


def dividir(numeros):
    if len(numeros) < 2:
        return "Erro: É necessário pelo menos dois números."

    resultado = numeros[0]

    for numero in numeros[1:]:
        if numero == 0:
            return "Erro: Divisão por zero não é permitida."

        resultado /= numero

    return resultado


def montar_historico(entrada, resultado, escolha):
    simbolos = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/"
    }

    simbolo = simbolos[escolha]

    return f"{f' {simbolo} '.join(map(str, entrada))} = {resultado}"


historico = []

operacoes = {
    "1": somar,
    "2": subtrair,
    "3": multiplicar,
    "4": dividir
}


while True:
    print(menu)
    escolha = input("Escolha uma opção: ")

    if escolha == "0":
        print("Saindo da calculadora...")
        break

    elif escolha == "5":
        print("\n===== HISTÓRICO =====")

        if not historico:
            print("Nenhuma operação realizada ainda.")

        else:
            for conta in historico:
                print(conta)

        input("\nPressione ENTER para voltar...")
        os.system("cls")


    elif escolha in operacoes:
        try:
            entrada = input("Digite os números separados por espaço: ").split()

            for i in range(len(entrada)):
                entrada[i] = float(entrada[i])
        except ValueError:
            print("Erro: Entrada inválida. Certifique-se de digitar apenas números.")
            os.system("cls")
            continue

        resultado = operacoes[escolha](entrada)

        historico.append(
            montar_historico(entrada, resultado, escolha)
        )

        print(f"O resultado é: {resultado}")


        continuar = input("\nDeseja fazer outra conta? (s/n): ").lower()

        if continuar == "n":
            print("Saindo da calculadora...")
            break

        os.system("cls")


    else:
        print("Opção inválida.")

        continuar = input("\nDeseja fazer outra conta? (s/n): ").lower()

        if continuar == "n":
            print("Saindo da calculadora...")
            break

        os.system("cls")