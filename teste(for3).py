import math

quant=int(input("Quantas equações você deseja calcular: "))

for i in range(quant):
    a=int(input("Digite o valor de a: "))
    if a == 0:
        print("PROGRAMA INVÁLIDO")
    else:
        b=int(input("Digite o valor de b: "))
        c=int(input("Digite o valor de c: "))


    delta= (b**2) - (4*a*c)
    raiz= -b/ 2*a
    raiz1= -b + math.sqrt(delta)/2*a
    raiz2= -b - math.sqrt(delta)/2*a

    if delta==0:
        print("Equação possui apenas uma raiz real")
        print(f"O valor da raiz é {raiz}")
    elif delta > 0:
        print("Equação possui duas raiz reais")
        print(f"A primeira raiz é {raiz1}")
        print(f"A segunda raiz é {raiz2}")
    else:
        ("Equação nao possui raízes")