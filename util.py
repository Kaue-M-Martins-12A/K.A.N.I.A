for letra in texto:
  print(letra, end="", flush=True)
  time.sleep(0.05)  # Tempo de espera em segundos (0.05s por letra)

print()  # Pula linha no final

def escrever_lento(texto, atraso=0.05):
  for letra in texto:
    print(letra, end="", flush=True)
    time.sleep(atraso)
  print()