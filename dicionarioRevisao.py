import os 
os.system('clear || cls')

cadastro1 = {'nome': 'Murilo', #criação de um dicionário com chaves
            'matrícula': 200938476,
            'dia_cadastro': 25, #repare que cada par chave e valor é separado por vírgula
            'mês_cadastro': 'Agosto',
            'turma': '2A' 
}

print(cadastro1['nome']) #print em uma chave, mostra o seu valor (Murilo)
print(cadastro1['matrícula']) #valor 200938476
cadastro1['nome'] = 'Murilo Ribeiro de Oliveira' #atualizar um valor de acordo com a chave
print('nome atualizado:',cadastro1['nome']) #mostra o novo valor
cadastro1['Data de Nascimento'] = '27/02/2003' #adiciona um novo campo e valor
print(cadastro1) #mostra o dicionário por completo
del cadastro1['nome'] #apaga a chave 'nome' e ,consequentemente, seu valor
print(cadastro1) #mostra mostra o dicionário por completo sem a chave nome