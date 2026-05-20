quant=int(input("Qual a quantidade de corredores? "))

tempo=[]
cont=0 

for i in range(quant):
    tempo= (int(input("Tempo de cada corredor: ")))

    if tempo < 30:
        print("Elite")
        cont += 1

    elif tempo >= 30 and tempo <= 45:
        print("Amador")
        cont += 1

    else:
        print("Iniciante")
        cont += 1

print(f"Quantidades de corredores em cada categoria: {cont}")