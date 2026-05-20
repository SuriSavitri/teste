# quant=int(input("Digite a quantidade de funcionários aptos a aposentadoria: "))

nomes=[]
idades=[]
contador = 0 

#while -> se a idade for inválida, não conta e repete
while True:
    quant=int(input("Digite a quantidade de funcionários aptos a aposentadoria: "))

    nome=input("Digite seu nome: ")
    idade=int(input("Digite a sua idade: "))

    if idade < 60:
        print("Idade inválida!")
    else:
        nomes.append(nome)
        idades.append(idade)
        contador+=1
        
    if contador > quant:
        break
        
print("\nFuncionários a se aposentar em 2025")

for i in range(len(nomes)): #lista -> precisa do for para mostrar todos os possivéis casos
    print(f"Nome:{nomes[i]}\tIdade:{idades[i]}")

maior=max(idades)
posicao=idades.index(maior)

print(f"\nFuncionário mais antigo: {nomes[posicao]} {maior} anos")

media= sum(idades)/len(idades)

print(f"Média das idades das aposentadorias: {media:.2f}")

