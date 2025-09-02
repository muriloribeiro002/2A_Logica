import os
os.system('cls || clear')

class Perfil(object):
  def __init__ (self, nome, telefone, empresa):
    self.nome = nome
    self.telefone = telefone
    self.empresa = empresa
    self.__curtidas = 0
  def imprimir(self):
    return(f'Nome: {self.nome}. Telefone: {self.telefone}. Empresa: {self.empresa}')

yasmin = Perfil('Yasmin', '99123-4564', 'Microsoft') 
nicolas = Perfil('Nicolas', '99123-5764', 'Google') 
print(yasmin.imprimir())
print(nicolas.imprimir())