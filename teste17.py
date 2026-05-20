quant=int(input("Digite a quantidade de colaboradores aptos ao bônus: "))

nomes=[]
salarios=[]
i=0

while i < quant:
    nome=input("Digite seu nome: ")
    salario=int(input("Digite o seu salário: "))

    if salario >= 3000:
        print("Salário insuficiente para o bônus")
    else:
        nomes.append(nome)
        salarios.append(salario)
        i+=1

print("Colaboradores com bônus")
for i in range(len(nomes)):
    print(f"Nome:{nomes[i]}\tSalário:{salarios[i]}")

maior=max(salarios)
posicao=salarios.index(maior)
print(f"\nO colaborador com maior salário é: {nomes[posicao]}, {maior} reais")

menor=min(salarios)
posicao_menor=salarios.index(menor)
print(f"Colaborador com menor salário é: {nomes[posicao_menor]}, {menor} reais")

media=sum(salarios)/len(salarios)
print(f"A média salarial dos colaboradores é: {media:.2f}")

cont=0
for i in range(len(salarios)):
    if salarios[i]>media:
        cont+=1
print(f"Quantos são os Colaboradores que ganham acima da média: {cont}")

#Sempre que pedir “quantos”:                  cont=0
# cria contador (cont = 0)          ou        for salario in salarios:
# usa for                                          if salario > media:
# usa if                                                cont += 1
# incrementa (cont += 1)
