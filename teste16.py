quant=int(input("Quantidade de teclados analizados: "))

teclado=[]

for i in range(quant):
    teclado.append(int(input("Digite o tipo de stuação (1-4): ")))

cont=[0, 0, 0, 0]

for problemas in teclado:
    cont[problemas-1] += 1

situação=["Teclas_não_funcionam", "Sujo", "Cabo_danificado", "Quebrado"]
print("\nSituação\t\t\tQuantidade\t\t\tPercentual")
for i in range(4):
    print(f"{situação[i]}\t\t\t\t{cont[i]}\t\t\t{cont[i]/quant*100:.2f}%")

#qual foi o problema mais comum:
maior=max(cont)
#me diga em qual posição está o valor 8 dentro da lista
posicao=cont.index(maior)
print(f"\nProblema mais comum: {situação[posicao]} ")

#se fizer isso -> print(f"Problema mais comum: {posicao}") - saída: Problema mais comum: 2