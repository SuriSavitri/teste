soma=0
cont=0
temperatura=1

while temperatura>0:
    temperatura=float(input("Digite a sua temperatura: "))
    if temperatura==0:
        break 
    elif temperatura >= 20:
        print("Frio")
        cont += 1
    elif 21 >= temperatura == 30:
        print("Agradável")
        cont += 1
    else:
        print("Quente")
        cont += 1

    soma+=temperatura


print(f"Quantidade de temperaturas digitadas: {cont}")
print(f"Média das temperaturas: {soma/cont:.2f}")