import os 
os.system('cls || clear')

class Estoque:
  def __init__(self):
    self.__carros = [] # Inicializa a lista de carros vazia
  def get_marca(self):
    return self.__marca
  def set_marca(self, nova_marca):
    self.__marca = nova_marca
  def adicionar_carro(self, carro):
    self.__carros.append(carro)
    print(f"Carro {carro.get_marca()} {carro.get_modelo()} adicionado ao estoque.")
  
teste = Estoque.adicionar_carro('fusca')