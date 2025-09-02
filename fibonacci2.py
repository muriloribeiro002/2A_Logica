import os
os.system('clear||cls')

def fibonacci(n):
  if n == 0:
      fib = 0
  elif n == 1:
      fib = 1
  else:
      fib0 = 0   # F(0)
      fib1 = 1   # F(1)
      for i in range(2, n + 1):
          fib = fib0 + fib1
          fib0 = fib1
          fib1 = fib
  print(f"Fib({n}) = {fib}") #Fórmula como é pedida no enunciado
fibonacci(3)