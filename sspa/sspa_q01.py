quant=int(input("Qual a quantidade de mouses? "))

mouses=[]

for i in range(quant):
    mouses.append(int(input("Digite o tipo de defeito de (1-4): ")))

cont=[0, 0, 0, 0]

for defeitos in mouses:
   cont[defeitos-1] += 1

nomes=["NECESSITA_DA_ESFERA", "NECESSITA_DA_LIMPEZA", "NECESSITA_TROCA_DE_CABO_OU_CONECTOR", "QUEBRADO_OU_INUTILIZADO"]

print("\nSituação\t\t\t\tQuantidade\t\tPercentual")
for i in range(4):
    print(f"{nomes[i]}\t\t{cont[i]}\t\t{cont[i]/quant*100: .1f}%")
