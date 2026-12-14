
def adicionar_nome(nome):
    with open("dados/nomes.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Nome: {nome}\n")


def ler_nomes():
    with open("dados/nomes.txt", "r", encoding="utf-8") as arquivo:
        return arquivo.readlines()


def salvar_credencial(nome):
    with open("dados/credenciais.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Nome: {nome}\n")
