dicionario={}

quant = int(input("Digite a quantidade de alunos: "))

for i in range(quant): #leia o nome e as notas da quantidade dos alunos
    nome= input("Digite seu nome: ")

    n1= float(input("Digite sua nota 1: "))
    n2= float(input("Digite sua nota 2: "))
    n3= float(input("Digite sua nota 3: "))

    dicionario[nome] = [n1, n2, n3]  #As informações devem ser armazenadas em um dicionário

print(dicionario)

# percorrendo o dicionário com .items()
# O .items() pega cada elemento do dicionário em pares - (chave , valor) = (nome, notas)

for nome, notas in dicionario.items(): # for variavel1, variavel2 in alguma_coisa: - .items() recebe apenas 2 valores
    media = sum(notas) / 3

    print(f"A média de {nome} é {media:.2f}")