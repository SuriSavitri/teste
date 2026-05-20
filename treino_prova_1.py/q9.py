idade=[]

for i in range(8):
    idade.append(int(input("Digite a sua idade:")))

cont=[0,0,0,0]
for pessoas in idade:
    if 0>= pessoas <= 12:
        pesooas="Criança"
        cont[0]+=1
    elif 13>= pessoas <= 14:
        pesooas="Adolescente"
        cont[1]+=1
    elif 18>= pessoas <= 59:
        pessoas="Adulto"
        cont[2]+=1
    else:
        pessoas="Idoso"
        cont[3]+=1
     

print(f"\nPessoas em cada grupo: ")

for i in range(len(idade)):
    print(f"Idades: {idade[i]}\t\tClassificação:{pessoas}\t\tSoma: {cont[i]}")

media=sum(idade)/8
print(f"Média das idades: {media}")
