'''
x=0
while x <2:
  print("ETEC - Belém exibido",x)
  x=x+1
'''
while True:  
  nome=input("Digite neome: ")
  vezes=int(input("Digite o numero de repetição: "))
  n=1
  while n<=vezes:
    print(nome,"exibindo",n,"vezes")
    n=n+1
  opcao = input("Digite x para sair: ")
  if opcao =="x":
    break
