quant=int(input("Quantos clientes participaram? "))

nota=[]

for i in range(quant):
    nota.append(int(input("Digite uma nota de (1-5): ")))

cont=[0,0,0,0,0]
for item in nota:
    cont[item-1] += 1

nomes=["Muito Insatisfeito", "Insatisfeito", "Neutro", "Muito Satisfeito", "Satisfeito"]

print(f"A quantidade de {nomes[i]} é {cont[i]}")
print(f"A média das notas é {sum(nota)/quant}")