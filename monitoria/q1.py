
matriz=[]
maior=0

for i in range(3):
    linha=[]
    for j in range(3):
        num= int(input(f"Digite o elemento da matriz [{i}][{j}]: "))
        linha.append(num)
        if num > maior:
            maior= num
    matriz.append(num)

print(matriz)
print(maior)