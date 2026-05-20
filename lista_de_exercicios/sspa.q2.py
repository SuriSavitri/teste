quant=int(input("Qual a quantidade de alunos? "))

nomes=[]
freq=[]

for i in range(quant):
    nome= input(f"Nome do aluno {i+1}: ")
    nomes.append(nome)
    freq.append(float(input(f"Frequência de {nome}: ")))


print("Alunos freprovados por falta: ")
for i in range(quant):
    if freq[i] < 75:
        print(f"{nomes[i]}")


soma=sum(freq)
print(f"Média da frequência dos alunos: {soma/quant:.1f}")