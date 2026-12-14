
import os

menu = """===== CALCULADORA =====

1 - Somar
2 - Subtrair
3 - Multiplicar
4 - Dividir
5 - Histórico de operações
0 - Sair
"""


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

    return f" {simbolo} ".join(map(str, entrada)) + f" = {resultado}"


historico = []

operacoes = {
    "1": somar,
    "2": subtrair,
    "3": multiplicar,
    "4": dividir
}


def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")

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
            continue

        elif escolha in operacoes:
            try:
                entrada = input(
                    "Digite os números separados por espaço: "
                ).split()

                if not entrada:
                    print("Erro: Digite pelo menos um número.")
                    input("Pressione ENTER para continuar...")
                    continue

                entrada = [float(numero) for numero in entrada]

            except ValueError:
                print("Erro: Entrada inválida.")
                input("Pressione ENTER para continuar...")
                continue

            resultado = operacoes[escolha](entrada)

            if isinstance(resultado, str):
                print(resultado)
            else:
                historico.append(
                    montar_historico(entrada, resultado, escolha)
                )
                print(f"O resultado é: {resultado}")

            input("\nPressione ENTER para continuar...")

        else:
            print("Opção inválida.")
            input("Pressione ENTER para continuar...")


if __name__ == "__main__":
    main()
