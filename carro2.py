import os 
os.system('cls || clear')

class Carro:
  def __init__(self, marca, modelo, ano, cor, preço):
    self.__marca = marca
    self.__modelo = modelo
    self.__ano = ano
    self.__cor = cor
    self.__preço = preço
  def get_marca(self):
    return self.__marca
  def set_marca(self, nova_marca):
    self.__marca = nova_marca
  def get_modelo(self):
    return self.__modelo
  def set_modelo(self, nova_modelo):
    self.__modelo = nova_modelo
  def get_cor(self):
    return self.__cor
  def set_cor(self, nova_cor):
    self.__cor = nova_cor
  def get_ano(self):
    return self.__ano
  def set_ano(self, nova_ano):
    self.__ano = nova_ano
  def get_preço(self):
    return self.__preço
  def set_preço(self, nova_preço):
    self.__preço = nova_preço
  
m4 = Carro('BMW', 'M4 CS', 2025, 'PRETO', 'R$ 1.400.000,00') #iniciando o objeto M4
print(m4.get_marca()) # mostra a marca do objeto M4
m4.set_marca('mercedes') # atualiza a marca do objeto M4
print(m4.get_marca()) #mostra a marca atualizada
print(m4.get_modelo()) # mostra a modelo do objeto M4
m4.set_modelo('Classe C') # atualiza a modelo do objeto M4
print(m4.get_modelo()) #mostra a modelo atualizada
print(m4.get_cor()) # mostra a cor do objeto M4
m4.set_cor('Prata') # atualiza a cor do objeto M4
print(m4.get_cor()) #mostra a cor atualizada
print(m4.get_ano()) # mostra a ano do objeto M4
m4.set_ano('2026') # atualiza a ano do objeto M4
print(m4.get_ano()) #mostra a ano atualizada
print(m4.get_preço()) # mostra a preço do objeto M4
m4.set_preço('R$ 400.000,00') # atualiza a preço do objeto M4
print(m4.get_preço()) #mostra a preço atualizada