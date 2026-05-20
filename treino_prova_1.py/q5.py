quant=int(input("Digite a quantidade de alunos: "))

nomes=[]
medias=[]

for i in range(quant):
    nome=input("Nome: ")
    nomes.append(nome)
    
    soma=0
    for j in range(3):
        nota= float(input("Digite suas notas: "))
        soma += nota
       
media=soma/3 
medias.append(media)
        
for i in range(quant):
    if medias[i]>=7:
        situacao="Aprovado"
    elif 5>= medias[i]==6.9:
        situacao="Recupereção"
    else:
        situacao="Reprovado"
        
print(situacao)
print("\n\t\Sistema Final")
print(f"\nNomes:\t\t\t\t\tMédia:\t\t\t\Situação:")
print(f"{nomes[i]}\t\t\t\t\t{media}\t\t\t{situacao}")

maior_media=max(medias)
media_geral=sum(medias)/quant
print(f"Maior média da turma: {maior_media}")
print(f"Media geral da turma: {media_geral}")

