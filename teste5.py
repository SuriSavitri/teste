
num=int(input("DIGITE A TABUADA DO: "))
com=int(input("COMEÇAR POR: "))
fim=int(input("TERMINAR EM: "))

for i in range(com, fim + 1):
    resul= num * i
    print(f"{num} x {i} = {resul}")
