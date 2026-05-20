quant = int(input("Digite a quantidade de mouses: "))

NECESSITA_DA_ESFERA=0
NECESSITA_DA_LIMPEZA=0
NECESSITA_DA_TROCA_DE_CABO_OU_CONECTOR=0
QUEBRADO_OU_INUTILIZADO=0

for i in range(5):
    num=int(input("Digite o tipo de defeito do mouse: "))
    if num==1:
        NECESSITA_DA_ESFERA += 1
    elif num==2:
        NECESSITA_DA_LIMPEZA += 1
    elif num==3:
        NECESSITA_DA_TROCA_DE_CABO_OU_CONECTOR += 1
    elif num==4:
        QUEBRADO_OU_INUTILIZADO += 1

print("\nSituação\t\t\t\tQuantidade\t\tPercentual")
print(f"NECESSITA DA ESFERA\t\t\t{NECESSITA_DA_ESFERA}\t\t\t{NECESSITA_DA_ESFERA/quant*100:.1f}%")
print(f"NECESSITA DA LIMPEZA\t\t\t{NECESSITA_DA_LIMPEZA}\t\t\t{NECESSITA_DA_LIMPEZA/quant*100:.1f}%")
print(f"NECESSITA DA TROCA DE CABO OU CONECTOR\t{NECESSITA_DA_TROCA_DE_CABO_OU_CONECTOR}\t\t\t{NECESSITA_DA_TROCA_DE_CABO_OU_CONECTOR/quant*100:.1f}%")
print(f"QUEBRADO OU INUTILIZADO\t\t\t{QUEBRADO_OU_INUTILIZADO}\t\t\t{QUEBRADO_OU_INUTILIZADO/quant*100:.1f}%")

