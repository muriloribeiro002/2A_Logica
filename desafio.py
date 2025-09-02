import os 
os.system('cls || clear')

def desafio(N):
    for i in range(1, N+1):
        print(i, i**2, i**3)
        print(i, i**2 + 1, i**3 + 1)
desafio(5)