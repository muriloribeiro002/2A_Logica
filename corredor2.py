import os
os.system('cls || clear')

pista = float(input('Digite o tamanho da pista'))
corrida = float(input('Digite quanto você deseja correr'))

if (pista > corrida):
  print(f'Você deve colocar a garrafa em {corrida} metros')
else:
  print(f'Você deve colocar a garrafa em {corrida-pista} metros') 