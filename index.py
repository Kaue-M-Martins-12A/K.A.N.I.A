
from util import escrever_lento, limpar
from arquivos import adicionar_nome, ler_nomes, salvar_credencial
import calculadora


def acessar_calculadora():
    calculadora.main()


def adiciona_nomes():
    nome = input("Digite o nome a ser adicionado: ")
    adicionar_nome(nome)
    escrever_lento("Nome adicionado com sucesso!")


def mostrar_nomes():
    nomes = ler_nomes()

    if not nomes:
        print("Nenhum nome cadastrado.")
        return

    for nome in nomes:
        print(nome.strip())


def sair():
    escrever_lento("Saindo do K.A.N.I.A. Até logo!")
    raise SystemExit


opcoes = {
    "1": acessar_calculadora,
    "2": adiciona_nomes,
    "3": mostrar_nomes,
    "4": sair
}


def main():
    limpar()

    texto = "Iniciando o K.A.N.I.A, aguarde um momento..."
    escrever_lento(texto, 0.05)

    escrever_lento(
        "Olá, Senhor! Seja bem-vindo. Poderia me dizer seu nome?",
        0.05
    )

    nome_autor = input("Digite seu nome: ")
    salvar_credencial(nome_autor)

    escrever_lento(
        f"Bem-vindo, {nome_autor}! É um prazer ter o senhor aqui.",
        0.05
    )

    while True:
        limpar()

        print("O que deseja fazer?")

        print("""
===== K.A.N.I.A =====

1 - Acessar calculadora
2 - Adicionar nomes
3 - Ler nomes
4 - Sair
""")

        opcao = input("Escolha uma opção: ")

        if opcao in opcoes:
            opcoes[opcao]()
        else:
            escrever_lento("Opção inválida!")

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nK.A.N.I.A encerrado pelo usuário.")
