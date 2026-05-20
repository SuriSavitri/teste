nota=[]

for i in range (5): 
    nota.append(float(input("Digite sua nota: ")))

média= sum(nota)/5
print(f"A média de nota dos alunos é: {média:.2f}")

for notas in nota:
    if notas>média:
        print(f"As notas que são superiores a média da turma são: {notas}")

