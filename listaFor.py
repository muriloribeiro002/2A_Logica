import os 
os.system('clear || cls')

alunos =  ['aprovado', 'reprovado', 'reprovado', 'aprovado','aprovado','aprovado','aprovado','aprovado','aprovado',]

contador = 0
for itens in alunos:
  if itens == 'reprovado':
    contador += 1

print(f'{contador} alunos foram reprovados')