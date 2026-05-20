quant=int(input("Quantos alunos existem? "))

nomes=[]
notas=[]
i=0

while i < quant:
    for i in range(quant):
        nome=input("Nome: ")
        nomes.append(nome)
        nota=float(input("Nota:"))
        notas.append(nota)
    
        if nota<7:
            print("Aluno reprovado")
        else:
            nomes.append(nome)
            notas.append(nota)
            i += 1

for i in range(len(nomes)):
    print(f"Alunos aprovados: {nomes[i]}")

maior_nota=max(nota)
print(f"Aluno com maior nota: {maior_nota}")
print(f"Média das notas: {sum(notas)/quant}")