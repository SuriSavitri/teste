nome=input("Digite seu nome: ").upper() #coloca a função direta no uper - letra maiuscula

for i in range(len(nome)): #percorrer a palavra em seu comprimento
    print(nome [:i+1]) #print o nome de letra por letra aumentando de 1 em 1 