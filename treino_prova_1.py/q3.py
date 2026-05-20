alturas=[]
maiores=0
menores=0
soma=0

for i in range(5):
    altura=(float(input("Digite a sua altura: ")))
    alturas.append(altura)

    if altura>1.70:
        maiores += 1
    else:
        menores += 1

print(f"Pessoas com altura maior de 1.70: {maiores}")
print(f"Print pessoas com altura menor ou igual a 1.70: {menores}")
soma += altura
print(f"Média entre as alturas: {soma/5}")