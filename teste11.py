notas=[]

for i in range (5): 
    notas.append(float(input("Digite sua nota: ")))

média= sum(notas)/5
print(f"A média de nota dos alunos é: {média:.2f}")

for nota in notas:
    if nota>média:
        print(f"A nota que foi superior a média da turma: {nota}")

