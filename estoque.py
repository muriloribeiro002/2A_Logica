import os
os.system('clear||cls')

class Estoque:
  def __init__(self,  marca, modelo, ano, cor, preço):
    self.__carros = [] # Inicializa a lista de carros vazia
    self.__marca = marca
    self.__modelo = modelo
    self.__ano = ano
    self.__cor = cor
    self.__preço = preço   
  def get_marca(self):
    return self.__marca
  def get_modelo(self):
    return self.__modelo
  def set_marca(self, nova_marca):
    self.__marca = nova_marca
  def adicionar_carro(self, carro):
    self.__carros.append(carro) 
    print(f"Carro {corolla.get_marca()} {corolla.get_modelo()} adicionado ao estoque.")

corolla = Estoque('toyota', 'corolla', '2025', 'prata', 'R$ 180.000,00')
corolla.adicionar_carro(corolla)