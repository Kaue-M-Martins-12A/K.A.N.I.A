import time, os, sys, random
import from util import escrever_lento

texto = "Iniciando o K.A.N.I.A, aguarde um momento..."



def acessar_calculadora():
    import calculadora
    calculadora.main()

def adiciona_nomes():
    nome = input("Digite o nome a ser adicionado: ")
    with open("dados/nomes.txt", "a") as f:
        f.write(f"Nome: {nome}\n")

def ler_nomes():
    with open("dados/nomes.txt", "r") as f:
        nomes = f.readlines()
    for nome in nomes:
        print(nome.strip())

def sair():
    escrever_lento("Saindo do K.A.N.I.A. Até logo!", 0.05)
    exit()

opcoes = {
    "1": acessar_calculadora,
    "2": adiciona_nomes,
    "3": ler_nomes,
    "4": sair
}


escrever_lento("Olá, Senhor! Seja bem-vindo, poderia me dizer seu nome?", 0.2)
with open("dados/credenciais.txt", "a") as credenciais:
    nome_autor = input("Digite seu nome: ")
    credenciais.write(f"Nome: {nome_autor}\n")
escrever_lento(f"Bem-vindo, {nome_autor}! É um prazer ter o senhor aqui.", 0.2)

while True:
  escrever_lento("Oque deseja fazer?")
  opcao = input("Digite 1 para acessar a calculadora, 2 para adicionar nomes a lista, 3 para ler nomes, 4 para sair: ")
  if opcao in opcoes:
    opcoes[opcao]()
  else:
    escrever_lento("Opção inválida. Por favor, escolha uma opção válida.", 0.2)