nome=[]
notas=[]
aprovado=[]
recuperacao=[]
reprovado=[]

for i in range(10):
    notas.append(float(input("Nota: ")))

for nota in notas:
    if nota >= 7:
        aprovado.append(nota)
    elif nota <= 4 and nota >= 6.9:
        recuperacao.append(nota)
    else:
        reprovado.append(nota)

print(f"Quantidade de alunos aprovados: {aprovado}")
print(f"Quantidade de alunos em recuperação: {recuperacao}")
print(f"Quantidade de alunos reprovados: {reprovado}")
print(f"Média da turma: {sum(notas)/10}")
