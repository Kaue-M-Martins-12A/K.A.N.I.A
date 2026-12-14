import time
import os


def escrever_lento(texto, atraso=0.05):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(atraso)
    print()


def limpar():
    os.system("cls" if os.name == "nt" else "clear")
