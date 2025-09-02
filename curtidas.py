import os
os.system("clear || cls")

class Perfil(object):
  'Classe padrão para perfis de usuários'
  def __init__(self, nome, telefone, empresa):
    self.nome = nome
    self.telefone = telefone
    self.empresa = empresa
    self.__curtidas = 0 #encapsulado
  def imprimir(self):
    print(f"Nome: {self.nome}, Telefone: {self.telefone}, Empresa: {self.empresa}")
  def get_curtidas(self):
    print(self.__curtidas)
  def curtir(self):
    self.__curtidas+=1 #encapsulado

daniel = Perfil('Daniel', '9911405938', 'Pizzaria Velho Mestre')
daniel.imprimir()   
daniel.curtir() #modificação possível pois é uma função da classe
daniel.curtir()
daniel.get_curtidas()

 




