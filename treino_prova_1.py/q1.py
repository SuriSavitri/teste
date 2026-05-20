#questão de lista

quant=int(input("Digite a quantidade de produtos que foram analisados: "))

defeito=[]

for i in range(quant):
    defeito.append(int(input("Diite o tipo de defeito (1-4): ")))

cont=[0, 0, 0, 0]

for item in defeito:
    cont[item - 1] += 1

nome=["Arranhado", "Quebrado", "Não liga", "Sem defeito"]

for i in range(4):
    print(f"A quantidade de {nome[i]} total foi de {cont[i]} ")
    print(f"O percentual para cada defeito foi {cont[i]/quant*100:.2f}%")