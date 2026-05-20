quant=int(input("Qual a quantidade de alunos? "))

    
aluno=[]
nomes=[]
notas=[]
i=0
if quant < 0:
    print("erro")
else:
    #while -> se a idade for inválida, não conta e repete
    while i < quant:
        for i in range(quant):
            nome=input("Nome: ")
            nota=int(input("Nota: "))
            
            if nota<7:
                print("Aluno reprovado")
            else:
                nomes.append(nome)
                notas.append(nota)
                i+=1
                    
    for i in range(len(nomes)):           
        print(f"Alunos aprovados: {nomes[i]}")

    maior_nota= max(notas)
    print(f"Aluno com a maior nota: {maior_nota}")

    print(f"Média das notas: {sum(notas)/quant}")