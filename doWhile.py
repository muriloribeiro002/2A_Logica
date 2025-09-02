import os 
os.system('clear || cls')

# while True:
#   continuar = input(str('Você deseja que essa mensagem continue aparecendo? (s/n)'))
#   if continuar.lower() != 's':
#     print('fim')
#     break

while True:
  menu = str(input('1. Somar 2 números\n2.Subtrair 2 números\n3. Sair'))
  if (menu == '1'):
    n1 = int(input('Digite o primeiro número'))
    n2 = int(input('Digite o segundo número'))
    print('O resultado da soma é', n1+n2)
  elif(menu == '2'):
    n1 = int(input('Digite o primeiro número'))
    n2 = int(input('Digite o segundo número'))
    print('O resultado da subtração é', n1-n2)
  else:
    print('FIM')
    break