import os
os.system('clear||cls')

def fibonacci(n):
  a, b = 0, 1
  for _ in range(n):
      a, b = b, a + b
  print(f"Fib({n}) = {a}")
  

n = int(input("Digite um número: "))
fibonacci(n)