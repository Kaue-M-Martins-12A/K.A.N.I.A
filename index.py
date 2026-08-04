import time

texto = "Iniciando o K.A.N.I.A, aguarde um momento..."

for letra in texto:
  print(letra, end="", flush=True)
  time.sleep(0.05)  # Tempo de espera em segundos (0.05s por letra)

print()  # Pula linha no final

def escrever_lento(texto, atraso=0.05):
  for letra in texto:
    print(letra, end="", flush=True)
    time.sleep(atraso)
  print()

def acessar_calculadora():
    import calculadora
    calculadora.main()

def adiciona_nomes():
    nome = input("Digite o nome a ser adicionado: ")
    with open("nomes.txt", "a") as f:
        f.write(f"Nome: {nome}\n")

def ler_nomes():
    with open("nomes.txt", "r") as f:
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
with open("credenciais.txt", "a") as credenciais:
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