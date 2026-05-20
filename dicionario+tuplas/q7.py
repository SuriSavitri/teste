dicionario={}

quant = int(input("Digite a quantidade de alunos: "))

for i in range(quant): #leia o nome e as notas da quantidade dos alunos
    nome= input("Digite seu nome: ")

    n1= float(input("Digite sua nota 1: "))
    n2= float(input("Digite sua nota 2: "))
    n3= float(input("Digite sua nota 3: "))

    dicionario[nome] = n1, n2, n3 

print(dicionario)

media_de_cada = n1+n2+n3/3

print(f"A média de {nome} é {media_de_cada}")