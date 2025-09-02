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

ferrariEnzo = Carro('Ferrari', 'Enzo', '2016', 'vermelho', 'R$ 15.000.000,00')
bmwM4 = Carro('Bmw', 'M4', '2025', 'prata', 'R$ 3.000.000,00')
print(ferrariEnzo.get_marca())
bmwM4.__marca = 'genérica' #modificação indevida, pois o atributo é encapsulado
print(bmwM4.get_marca()) #continua sendo BMW