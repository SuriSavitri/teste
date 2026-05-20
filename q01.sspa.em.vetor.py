quant = int(input("Digite a quantidade de mouses: "))

#criar uma lista vazia
mouses=[]

#entrada de dados
for i in range(quant):
    defeito = int(input("Selecione um defeito (1-4): "))
    #adicionar valores a lista
    mouses.append(defeito)

#mais profissional: mouses.append(int(input("Selecione um defeito (1-4): ")))

#contadores
cont=[0, 0, 0, 0]

#funciona assim: 
# cont[0] → tipo 1
# cont[1] → tipo 2
# cont[2] → tipo 3
# cont[3] → tipo 4
# Contando (for = percorrer):
# for item in mouses:
# if item == 1:
# cont[0] += 1
#  elif item == 2:
# cont[1] += 1
# elif item == 3:
# cont[2] += 1
# elif item == 4:
# cont[3] += 1

#mais profissional (contagem automática por índice):

for item in mouses:
    cont[item - 1] += 1

#relatório
nomes = ["NECESSITA_DA_ESFERA", "NECESSITA_DA_LIMPEZA", "NECESSITA_DA_TROCA_DE_CABO_OU_CONECTOR", "QUEBRADO_OU_INUTILIZADO"]

print("\nSituação\t\tQuantidade\tPercentual")

for i in range(4):
    print(f"{nomes[i]}\t\t{cont[i]}\t\t{cont[i]/quant*100:.1f}%")

    #for i in range(4) → repete 4 vezes
    # nomes[i] → pega o nome
    # cont[i] → pega a quantidade